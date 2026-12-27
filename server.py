"""SANAD loopback-only HTTP interface. All data and actions are fictional."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import argparse, json, threading, webbrowser

from simulation import Simulation, default_config, validate
from research import run_experiment, sensitivity, export_csv, report

ROOT = Path(__file__).resolve().parent
APP = "SANAD"
MAX_BODY = 100_000
MIME = {"/": ("index.html", "text/html; charset=utf-8"),
        "/app.js": ("app.js", "application/javascript; charset=utf-8"),
        "/style.css": ("style.css", "text/css; charset=utf-8")}
CSP = "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; font-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'"
class Lab:
    def __init__(self, test=False):
        self.lock = threading.RLock()
        self.sim = Simulation(default_config())
        self.test = test

    def action(self, route, body):
        with self.lock:
            if route == "/api/new":
                self.sim = Simulation(validate(body.get("config", {})))
                return self.sim.snapshot()
            if route == "/api/step":
                return self.sim.step()
            if route == "/api/pause":
                self.sim.pause()
                return self.sim.snapshot()
            if route == "/api/replay":
                return self.sim.replay(int(body["tick"]))
            if route == "/api/decision":
                self.sim.decide(str(body["request_id"]), str(body["decision"]), body.get("amount"))
                return self.sim.snapshot()
            if route == "/api/reallocate":
                self.sim.reallocate(str(body["from_id"]), str(body["to_id"]), body["amount"])
                return self.sim.snapshot()
            if route == "/api/priority":
                self.sim.set_priority(str(body["org_id"]), body["priority"])
                return self.sim.snapshot()
        if route == "/api/experiment":
            config=validate(body.get("config", {})); config["require_approval"]=False; runs=int(body.get("runs", 12))
            if not 2 <= runs <= 30: raise ValueError("Runs must be 2-30")
            experiment=run_experiment(config, runs=runs, seed=config["seed"])
            return {"experiment":experiment,"csv":export_csv(experiment),"report":report(config,experiment)}
        if route == "/api/sensitivity":
            config=validate(body.get("config", {})); config["require_approval"]=False; runs=int(body.get("runs", 6))
            if not 2 <= runs <= 12: raise ValueError("Sensitivity runs must be 2-12")
            return sensitivity(config, runs=runs, seed=config["seed"], strategy=config["strategy"])
        raise KeyError("Unknown endpoint")

class Handler(BaseHTTPRequestHandler):
    server_version="SANAD/0.1"
    def log_message(self,*args): pass
    def _headers(self, code, kind, size):
        self.send_response(code)
        self.send_header("Content-Type",kind)
        self.send_header("Content-Length",str(size))
        self.send_header("Cache-Control","no-store")
        self.send_header("X-Content-Type-Options","nosniff")
        self.send_header("Referrer-Policy","no-referrer")
        self.send_header("Content-Security-Policy",CSP)
        self.end_headers()
    def _json(self, value, code=200):
        data=json.dumps(value,ensure_ascii=False,allow_nan=False).encode("utf-8")
        self._headers(code,"application/json; charset=utf-8",len(data))
        self.wfile.write(data)
    def _allowed(self):
        return self.headers.get("Host") == f"127.0.0.1:{self.server.server_port}" and self.headers.get("Origin",f"http://127.0.0.1:{self.server.server_port}") == f"http://127.0.0.1:{self.server.server_port}"
    def do_GET(self):
        if not self._allowed(): return self._json({"error":"Local origin required"},403)
        route=urlsplit(self.path).path
        if route in MIME:
            file,kind=MIME[route]; data=(ROOT/"web"/file).read_bytes()
            self._headers(200,kind,len(data)); self.wfile.write(data)
        elif route == "/api/health":
            self._json({"app":APP,"version":"0.1.0","offline":True,"synthetic_only":True,"test":self.server.lab.test})
        elif route == "/api/bootstrap":
            self._json({"defaults":default_config(),"test":self.server.lab.test})
        elif route == "/api/state":
            with self.server.lab.lock: self._json(self.server.lab.sim.snapshot())
        else: self._json({"error":"Not found"},404)
    def do_POST(self):
        if not self._allowed(): return self._json({"error":"Local origin required"},403)
        if self.headers.get("Content-Type","").split(";")[0] != "application/json": return self._json({"error":"JSON required"},415)
        try:
            length=int(self.headers.get("Content-Length","0"))
            if not 0 < length <= MAX_BODY: return self._json({"error":"Invalid request size"},400)
            body=json.loads(self.rfile.read(length))
            if not isinstance(body,dict): raise ValueError("Object required")
            result=self.server.lab.action(urlsplit(self.path).path,body)
            self._json(result)
        except (KeyError, ValueError, TypeError, OverflowError) as e:
            self._json({"error":str(e).strip("'")[:300]},400)
        except Exception:
            self._json({"error":"Simulation operation failed; see local tests."},500)

def make_server(port=8782,test=False):
    server=ThreadingHTTPServer(("127.0.0.1",port),Handler)
    server.lab=Lab(test)
    return server

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--port",type=int,default=8782); p.add_argument("--no-open",action="store_true"); p.add_argument("--test-server",action="store_true")
    args=p.parse_args()
    try: server=make_server(args.port,args.test_server)
    except OSError:
        if not args.test_server and not args.no_open:
            from urllib.request import urlopen
            try:
                with urlopen(f"http://127.0.0.1:{args.port}/api/health",timeout=3) as response:
                    h=json.load(response)
                if h.get("app")==APP and not h.get("test"):
                    webbrowser.open(f"http://127.0.0.1:{args.port}/")
                    raise SystemExit(0)
            except SystemExit: raise
            except Exception: pass
        raise SystemExit("SANAD local port unavailable")
    url=f"http://127.0.0.1:{server.server_port}/"
    print("SANAD synthetic laboratory:",url,flush=True)
    if not args.no_open: threading.Timer(.5,lambda:webbrowser.open(url)).start()
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
