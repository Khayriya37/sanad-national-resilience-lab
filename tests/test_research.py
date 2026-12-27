"""Synthetic research unit tests and engine integration."""
import csv,io,json,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from research import interval,run_experiment,sensitivity,export_csv,report,STRATEGIES,PRIMARY,_row

class StatisticsTests(unittest.TestCase):
    def test_student_t_and_quantiles(self):
        a=interval([1,2,3])
        self.assertEqual(a["mean"],2)
        self.assertAlmostEqual(a["low"],2-4.303/(3**.5),places=8)
        self.assertAlmostEqual(a["high"],2+4.303/(3**.5),places=8)
        self.assertEqual(a["p50"],2)
        self.assertAlmostEqual(a["p95"],2.9)
        self.assertEqual(interval([1,None,float("nan"),True])["n"],1)
        self.assertIsNone(interval([1])["high"])
        self.assertIsNone(interval([])["mean"])
    def test_report_no_invented_comparison(self):
        r=report({},{"summary":{},"rows":[]})
        self.assertIn("No comparator selected",r["en"])
        self.assertIn("No sensitivity experiment supplied",r["en"])
        self.assertIn("حدود البحث",r["ar"])
    def test_csv_trial_rows(self):
        exp={"rows":[{"strategy":"hybrid","seed":17,"trial":1,"availability":88.2,"resource_conserved":True}]}
        data=list(csv.DictReader(io.StringIO(export_csv(exp))))
        self.assertEqual(len(data),1);self.assertEqual(data[0]["availability"],"88.2")
        with self.assertRaises(ValueError):
            export_csv({"rows":[{"strategy":"hybrid","seed":"=1+1"}]})

class EngineResearchTests(unittest.TestCase):
    def setUp(self):
        from simulation import default_config
        self.cfg=default_config()
        self.cfg.update(steps=8,organisations_per_sector=1)
    def test_reproducibility_seed_pairing_and_mean(self):
        a=run_experiment(self.cfg,3,42)
        b=run_experiment(self.cfg,3,42)
        self.assertEqual(a,b)
        self.assertEqual(a["strategies"],list(STRATEGIES))
        self.assertEqual(len(a["rows"]),15)
        for strategy in STRATEGIES:
            rows=[r for r in a["rows"] if r["strategy"]==strategy]
            self.assertEqual([r["seed"] for r in rows],a["seeds"])
            self.assertAlmostEqual(a["summary"][strategy]["availability"]["mean"],sum(r["availability"] for r in rows)/3)
            self.assertTrue(all(r["resource_conserved"] is True for r in rows))
        self.assertEqual(a["reference"],"centralised")
        reference={r["seed"]:r for r in a["rows"] if r["strategy"]==a["reference"]}
        variant=[r for r in a["rows"] if r["strategy"]=="hybrid"]
        delta=[r["availability"]-reference[r["seed"]]["availability"] for r in variant]
        self.assertAlmostEqual(a["paired_differences"]["hybrid"]["availability"]["mean"],sum(delta)/3)
        self.assertEqual(len(list(csv.DictReader(io.StringIO(export_csv(a))))),15)
        r=report(self.cfg,a)
        self.assertIn("Mean paired difference",r["en"]);self.assertIn("متوسط الفرق المقترن",r["ar"])
        self.assertNotIn("No comparator selected",r["en"])
        self.assertTrue(all(k in a["summary"]["hybrid"] for k in PRIMARY))
    def test_sensitivity_factors_apply(self):
        a=sensitivity(self.cfg,2,42,"hybrid")
        self.assertEqual({r["factor"] for r in a["rows"]},{"resource_scale","uncertainty"})
        seeds={tuple(x["seed"] for x in r["raw_rows"]) for r in a["rows"]}
        self.assertEqual(len(seeds),1)
        self.assertTrue(all(r["metrics"]["availability"]["n"]==2 for r in a["rows"]))
        resource=[r for r in a["rows"] if r["factor"]=="resource_scale"]
        self.assertLess(resource[0]["metrics"]["resource_total"]["mean"],resource[-1]["metrics"]["resource_total"]["mean"])
        uncertain=[r for r in a["rows"] if r["factor"]=="uncertainty"]
        self.assertGreater(len({tuple(t["generated_work"] for t in r["raw_rows"]) for r in uncertain}),1)
        exp=run_experiment(self.cfg,1,42,["hybrid"])
        self.assertNotIn("No sensitivity experiment supplied",report(self.cfg,exp,a)["en"])
    def test_automatic_benchmark_and_first_recovery_metrics(self):
        manual=dict(self.cfg,require_approval=True)
        exp=run_experiment(manual,2,73,["hybrid"])
        self.assertIs(exp["config"]["require_approval"],False)
        self.assertEqual(exp["decision_mode"],"automatic_simulation_only")
        expected=run_experiment(dict(self.cfg,require_approval=False),2,73,["hybrid"])
        self.assertEqual(exp,expected)
        for row in exp["rows"]:
            self.assertIsInstance(row["recovery_duration_observed"],bool)
            self.assertEqual(row["recovery_duration_count"]+row["recovery_duration_censored"],row["affected_organisations"])
            if not row["recovery_duration_observed"]:
                self.assertIsNone(row["mean_recovery_minutes"])
        no_observation=_row({"mean_recovery_minutes":None,"recovery_duration_count":0,"recovery_duration_censored":2,"recovery_duration_observed":False},"hybrid",1,1)
        self.assertIsNone(no_observation["mean_recovery_minutes"])
        self.assertIs(no_observation["recovery_duration_observed"],False)
        self.assertEqual(no_observation["recovery_observation_fraction"],0)
        text=report(self.cfg,exp)["en"]
        self.assertIn("automatic policy decisions inside the fictional simulation only",text)
        self.assertIn("First recovery duration",text)
    def test_input_constraints(self):
        for args in [(0,42,None),(201,42,None),(2,-1,None),(2,42,["unknown"]),(2,42,["hybrid","hybrid"])]:
            with self.assertRaises(ValueError):run_experiment(self.cfg,*args)
if __name__=="__main__":unittest.main()
