"""SANAD fictional resilience engine tests: no live data or infrastructure."""
import unittest,json,math
from copy import deepcopy
import simulation

class SimulationTests(unittest.TestCase):
    def test_initial_config_and_sectors(self):
        s=simulation.Simulation().snapshot()
        self.assertEqual(s["tick"],0);self.assertEqual(s["time_minutes"],0)
        self.assertEqual(len(s["organisations"]),24)
        self.assertEqual({x["sector"] for x in s["organisations"]},{x[0] for x in simulation.SECTORS})
        self.assertEqual(len(s["history"]),1)
        self.assertEqual(s["metrics"]["availability"],100)
        self.assertTrue(s["metrics"]["resource_conserved"])
        self.assertEqual(s["metrics"]["resource_total"],s["initial_total_resources"])

    def test_repeatability_and_faster_metrics(self):
        c={"seed":13,"scenario":"combined","strategy":"cooperative","steps":12}
        a=simulation.simulate(c);b=simulation.simulate(c)
        self.assertEqual(a,b);self.assertEqual(a["metrics"],simulation.simulate_metrics(c))
        self.assertNotEqual(a["scheduled_events"],simulation.simulate(dict(c,seed=14))["scheduled_events"])
        json.dumps(a,allow_nan=False)

    def test_policy_comparison_common_exogenous_schedule(self):
        c={"seed":42,"scenario":"combined","steps":24}
        results=[simulation.simulate(dict(c,strategy=x)) for x in simulation.STRATEGIES]
        for x in results:
            self.assertEqual(x["scheduled_events"],results[0]["scheduled_events"])
            self.assertEqual(x["initial_total_resources"],results[0]["initial_total_resources"])
            self.assertEqual(x["metrics"]["generated_work"],results[0]["metrics"]["generated_work"])
            self.assertEqual(x["status"],"completed")
        by={x["config"]["strategy"]:x for x in results}
        self.assertEqual(by["independent"]["metrics"]["transfers"],0)
        self.assertEqual(by["independent"]["metrics"]["requests"],0)
        self.assertFalse(by["independent"]["metrics"]["coordination_observed"])
        self.assertGreater(by["cooperative"]["metrics"]["transfers"],0)
        self.assertNotEqual(by["cooperative"]["metrics"],by["centralised"]["metrics"])
        org={o["id"]:o for o in by["decentralised"]["organisations"]}
        self.assertTrue(all(org[t["from_id"]]["sector"]==org[t["to_id"]]["sector"] for t in by["decentralised"]["transfers"]))

    def test_conservation_every_step_and_work_accounting(self):
        c=simulation.Simulation({"scenario":"combined","strategy":"cooperative","severity":5,"steps":24})
        initial=c.snapshot()["initial_total_resources"]
        for _ in range(24):
            s=c.step()
            self.assertEqual(sum(o["resource"] for o in s["organisations"]),initial)
            self.assertTrue(s["metrics"]["resource_conserved"])
            for o in s["organisations"]:
                self.assertGreaterEqual(o["resource"],o["reserve"])
                self.assertGreaterEqual(o["backlog"],0)
                self.assertEqual(o["generated_work"],o["backlog"]+o["recovered"])
            self.assertEqual(s["metrics"]["generated_work"],s["metrics"]["recovered_work"]+s["metrics"]["total_backlog"])
        self.assertEqual(s["status"],"completed")
        self.assertEqual(s["metrics"]["transferred_units"],sum(t["amount"] for t in s["transfers"]))
        self.assertEqual(s,c.step())

    def test_manual_approval_and_rejection(self):
        c=simulation.Simulation({"scenario":"combined","strategy":"cooperative","require_approval":True})
        s=c.run();self.assertEqual(s["status"],"paused")
        self.assertGreater(s["metrics"]["pending_requests"],0);self.assertEqual(s["metrics"]["transfers"],0)
        self.assertEqual(c.run(),s) # unresolved queue requires user choice
        q=next(q for q in s["requests"] if q["status"]=="pending")
        donor=next(o for o in s["organisations"] if o["id"]==q["from_id"])
        amount=min(q["amount"],c._surplus(donor))
        self.assertGreater(amount,0)
        a=c.decide(q["id"],"approve",amount);self.assertEqual(a["metrics"]["transfers"],1)
        self.assertEqual(a["metrics"]["resource_total"],s["metrics"]["resource_total"])
        self.assertEqual(a["transfers"][-1]["source"],"human")
        self.assertEqual(a["metrics"]["approved_requests"],1)
        with self.assertRaises(ValueError):c.decide(q["id"],"approve")
        p=next((q for q in a["requests"] if q["status"]=="pending"),None)
        if p:
            b=c.decide(p["id"],"reject")
            self.assertEqual(b["metrics"]["rejected_requests"],1)
            self.assertEqual(b["metrics"]["transfers"],1)

    def test_partial_approval_manual_reallocation_priority(self):
        c=simulation.Simulation({"scenario":"combined","require_approval":True,"strategy":"cooperative"})
        s=c.run()
        q=next(q for q in s["requests"] if q["status"]=="pending" and q["amount"]>=2)
        j=c.set_priority(q["to_id"],5)
        self.assertEqual(next(o["priority"] for o in j["organisations"] if o["id"]==q["to_id"]),5)
        self.assertEqual(next(x["priority"] for x in j["requests"] if x["id"]==q["id"]),5)
        p=c.decide(q["id"],"partial",1)
        updated=next(x for x in p["requests"] if x["id"]==q["id"])
        self.assertEqual(updated["decision"],"partial")
        self.assertEqual(updated["transferred"],1)
        donor=next(o for o in p["organisations"] if o["resource"]>o["reserve"])
        recipient=next(o for o in p["organisations"] if o["id"]!=donor["id"])
        result=c.reallocate(donor["id"],recipient["id"],1)
        self.assertEqual(result["metrics"]["resource_total"],p["metrics"]["resource_total"])
        self.assertEqual(result["metrics"]["transfers"],p["metrics"]["transfers"]+1)
        with self.assertRaises(ValueError):c.reallocate(donor["id"],recipient["id"],9999)
        with self.assertRaises(ValueError):c.reallocate(donor["id"],donor["id"],1)

    def test_resume_and_replay(self):
        c=simulation.Simulation({"steps":12,"scenario":"combined"})
        s=c.run(5);r=simulation.Simulation.from_state(json.loads(json.dumps(s)))
        self.assertEqual(c.snapshot(),r.snapshot())
        self.assertEqual(c.step(),r.step())
        later=c.run()
        replay=c.replay(3);self.assertEqual(replay["status"],"replay");self.assertEqual(replay["tick"],3)
        self.assertEqual(replay["metrics"],later["history"][3]["metrics"])
        self.assertEqual(replay["organisations"],later["history"][3]["organisations"])
        self.assertTrue(all(e["tick"]<=3 for e in replay["events"]))
        self.assertTrue(all(t["tick"]<=3 for t in replay["transfers"]))
        self.assertEqual(later,c.snapshot())
        replay["organisations"][0]["resource"]=9999;self.assertEqual(later,c.snapshot())

    def test_sensitivity_axes_are_effective(self):
        c={"seed":42,"scenario":"combined"}
        small=simulation.simulate(dict(c,resource_scale=.75));large=simulation.simulate(dict(c,resource_scale=1.25))
        self.assertLess(small["initial_total_resources"],large["initial_total_resources"])
        self.assertEqual(small["scheduled_events"],large["scheduled_events"])
        self.assertNotEqual(small["metrics"],large["metrics"])
        calm=simulation.simulate(dict(c,uncertainty=0));var=simulation.simulate(dict(c,uncertainty=2))
        self.assertEqual([(x["tick"],x["org_id"],x["type"]) for x in calm["scheduled_events"]],[(x["tick"],x["org_id"],x["type"]) for x in var["scheduled_events"]])
        self.assertNotEqual(calm["metrics"]["generated_work"],var["metrics"]["generated_work"])

    def test_override_priority_and_bounds(self):
        c=simulation.Simulation({"organisations_per_sector":1,"organisations":[{"id":"GOV-01","staff":20,"capacity":100,"resource":12,"reserve":3,"priority":1,"demand":90}]})
        o=next(o for o in c.snapshot()["organisations"] if o["id"]=="GOV-01")
        self.assertEqual([o[k] for k in ("staff","capacity","resource","reserve","priority","demand")],[20,100,12,3,1,90])
        for bad in ({"steps":181},{"steps":0},{"interval_minutes":121},{"strategy":"actual"},{"scenario":"real"},
                    {"organisations_per_sector":9},{"seed":-1},{"severity":6},{"uncertainty":-1},{"resource_scale":float("nan")},
                    {"organisations":[{"id":"UNKNOWN","staff":10}]},{"organisations":[{"id":"GOV-01","resource":3,"reserve":4}]},
                    {"organisations":[{"id":[],"staff":4}]}):
            with self.subTest(bad=bad),self.assertRaises(ValueError):simulation.Simulation(bad)
        with self.assertRaises(ValueError):c.set_priority("GOV-01",6)
        with self.assertRaises(ValueError):c.replay(2)

    def test_recovery_duration_and_fictional_relationships(self):
        c=simulation.Simulation({"scenario":"third_party","steps":24,"seed":42})
        initial=c.snapshot()
        self.assertIsNone(initial["metrics"]["mean_recovery_minutes"])
        self.assertFalse(initial["metrics"]["recovery_duration_observed"])
        self.assertEqual(len(initial["relationships"]),len(initial["organisations"]))
        org={o["id"]:o for o in initial["organisations"]}
        self.assertTrue(all(org[r["from_id"]]["sector"]!=org[r["to_id"]]["sector"] for r in initial["relationships"]))
        first=c.step()
        blocked=[r for r in first["relationships"] if r["status"]=="unavailable"]
        self.assertTrue(blocked)
        self.assertTrue(any(e["type"]=="relationship_unavailable" for e in first["events"]))
        exercised=False
        for r in blocked:
            donor=next(o for o in c.snapshot()["organisations"] if o["id"]==r["from_id"])
            if donor["resource"]>donor["reserve"]:
                with self.assertRaises(ValueError):c.reallocate(r["from_id"],r["to_id"],1)
                exercised=True
                break
        self.assertTrue(exercised)
        done=c.run()
        self.assertTrue(any(e["type"]=="relationship_restored" for e in done["events"]))
        durations=[o["recovery_duration_minutes"] for o in done["organisations"] if o["recovery_duration_minutes"] is not None]
        self.assertTrue(durations)
        self.assertEqual(done["metrics"]["mean_recovery_minutes"],round(sum(durations)/len(durations),3))
        self.assertEqual(done["metrics"]["recovery_duration_count"]+done["metrics"]["recovery_duration_censored"],done["metrics"]["affected_organisations"])
        self.assertEqual(c.replay(1)["relationships"],first["relationships"])
        self.assertTrue(done["metrics"]["resource_conserved"])

    def test_all_scenarios_finite_and_bounded(self):
        for scenario in simulation.SCENARIOS:
            with self.subTest(scenario=scenario):
                s=simulation.simulate({"scenario":scenario,"steps":5,"organisations_per_sector":1})
                self.assertEqual(s["tick"],5);self.assertEqual(len(s["history"]),6)
                self.assertGreater(s["metrics"]["affected_organisations"],0)
                for k,v in s["metrics"].items():
                    if v is None:self.assertEqual(k,"mean_recovery_minutes")
                    else:self.assertTrue(math.isfinite(float(v)),k)
                json.dumps(s,allow_nan=False)
        c=simulation.Simulation({"steps":180,"organisations_per_sector":1})
        s=c.run();self.assertEqual(len(s["history"]),181)
        self.assertEqual(s["tick"],180)

if __name__=="__main__":unittest.main()
