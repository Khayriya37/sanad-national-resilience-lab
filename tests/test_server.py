import unittest, threading, socket, json
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from server import make_server

class HttpTests(unittest.TestCase):
    def setUp(self):
        self.server=make_server(0,True)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True); self.thread.start()
        self.url=f"http://127.0.0.1:{self.server.server_port}"
    def tearDown(self):
        self.server.shutdown(); self.server.server_close(); self.thread.join(timeout=2)
    def req(self,path,data=None,headers=None):
        h=dict(headers or {})
        if data is not None:h["Content-Type"]="application/json"
        r=Request(self.url+path,data=None if data is None else json.dumps(data).encode(),headers=h)
        with urlopen(r,timeout=10) as resp:return json.load(resp)
    def test_idle_connection_and_local_guards(self):
        with socket.create_connection(("127.0.0.1",self.server.server_port)) as idle:
            h=self.req("/api/health");self.assertTrue(h["synthetic_only"]);self.assertTrue(h["test"])
        with self.assertRaises(HTTPError) as err:self.req("/api/health",headers={"Host":"example.invalid"})
        self.assertEqual(err.exception.code,403)
        with self.assertRaises(HTTPError) as err:self.req("/api/step",{},{"Origin":"https://example.invalid"})
        self.assertEqual(err.exception.code,403)
        with self.assertRaises(HTTPError):self.req("/api/priority",{"org_id":"GOV-01","priority":99})
    def test_end_to_end(self):
        c=self.req("/api/bootstrap")["defaults"];c.update(steps=12,organisations_per_sector=1,scenario="combined",require_approval=True)
        start=self.req("/api/new",{"config":c});total=start["metrics"]["resource_total"]
        frame=self.req("/api/step",{});self.assertEqual(frame["tick"],1)
        pending=[x for x in frame["requests"] if x["status"]=="pending"];self.assertTrue(pending)
        accepted=self.req("/api/decision",{"request_id":pending[0]["id"],"decision":"approve"})
        self.assertEqual(accepted["metrics"]["resource_total"],total);self.assertTrue(accepted["metrics"]["resource_conserved"])
        changed=self.req("/api/priority",{"org_id":"GOV-01","priority":2})
        self.assertEqual(changed["organisations"][0]["priority"],2)
        replay=self.req("/api/replay",{"tick":0});self.assertEqual(replay["tick"],0);self.assertEqual(self.req("/api/state")["tick"],1)
        out=self.req("/api/experiment",{"config":c,"runs":2})
        self.assertEqual(len(out["experiment"]["rows"]),10)
        self.assertIn("strategy",out["csv"]);self.assertTrue(out["report"]["ar"])
        result=self.req("/api/sensitivity",{"config":c,"runs":2})
        self.assertTrue(result["rows"])
if __name__=="__main__":unittest.main()
