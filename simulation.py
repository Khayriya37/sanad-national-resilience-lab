"""SANAD abstract national resilience simulation, Python stdlib only.

Fictional sectors, generic disruption workloads and durable abstract support
units. No actual infrastructure, maps, operational records, network or robotics.
"""
from __future__ import annotations
from copy import deepcopy
from collections import Counter
from hashlib import sha256
from random import Random
from math import ceil,isfinite
from statistics import mean
from typing import Any

VERSION="1.0.0"
MAX_STEPS=180
STRATEGIES=("centralised","decentralised","hybrid","independent","cooperative")
SCENARIOS=("balanced","service_disruption","supply_shortage","resource_limit","staff_shortage","communications","third_party","natural_disaster","combined")
SECTORS=(
 ("government","Government services","الخدمات الحكومية","GOV",4),
 ("healthcare","Healthcare services","الخدمات الصحية","HEA",5),
 ("transportation","Transportation","النقل","TRA",3),
 ("financial_services","Financial services","الخدمات المالية","FIN",3),
 ("telecommunications","Telecommunications","الاتصالات","TEL",4),
 ("energy_utilities","Energy and utilities","الطاقة والمرافق","ENE",5),
 ("manufacturing","Manufacturing","التصنيع","MAN",3),
 ("emergency_support","Emergency support","الدعم في حالات الطوارئ","EME",5),
)
SECTOR_LABELS={s:(en,ar) for s,en,ar,_,_ in SECTORS}
STRATEGY_LABELS={
 "centralised":("Centralised coordination","التنسيق المركزي"),"decentralised":("Decentralised coordination","التنسيق اللامركزي"),
 "hybrid":("Hybrid coordination","التنسيق الهجين"),"independent":("Independent operation","التشغيل المستقل"),"cooperative":("Cooperative support","الدعم التعاوني")}
SCENARIO_LABELS={
 "balanced":("Mixed routine disruptions","اضطرابات افتراضية متنوعة"),"service_disruption":("Service disruption","اضطراب الخدمة"),
 "supply_shortage":("Support availability constraint","قيد توافر الدعم"),"staff_shortage":("Staff availability constraint","قيد توافر الموظفين"),
 "communications":("Coordination delay","تأخر التنسيق"),"resource_limit":("Support resource limitation","قيود موارد الدعم"),"third_party":("Third-party support unavailability","عدم توفر دعم الطرف الثالث"),"natural_disaster":("Generic natural disaster exercise","تمرين افتراضي لكارثة طبيعية"),"combined":("Combined disruptions","اضطرابات مشتركة")}

def default_config():
    return dict(name="Fictional national resilience exercise",seed=42,strategy="hybrid",steps=24,interval_minutes=15,
      organisations_per_sector=3,require_approval=False,severity=3,scenario="balanced",resource_scale=1.0,uncertainty=1.0,organisations=[])

def _num(value,label,lo,hi,integer=False):
    if isinstance(value,bool):raise ValueError(f"{label} must be numeric.")
    try:n=float(value)
    except (TypeError,ValueError,OverflowError):raise ValueError(f"{label} must be numeric.") from None
    if not isfinite(n) or not lo<=n<=hi or (integer and not n.is_integer()):
        raise ValueError(f"{label} must be {'an integer' if integer else 'a number'} between {lo} and {hi}.")
    return int(n) if integer else n

def _bool(value,label):
    if isinstance(value,bool):return value
    if isinstance(value,(str,int)):
        s=str(value).strip().lower()
        if s in ("1","true","yes","on"):return True
        if s in ("0","false","no","off"):return False
    raise ValueError(f"{label} must be boolean.")

def _rng(seed,*parts):
    return Random(int.from_bytes(sha256(repr((seed,*parts)).encode()).digest()[:16],"big"))

def validate(config=None):
    if config is None:config={}
    if not isinstance(config,dict):raise ValueError("Configuration must be an object.")
    d=default_config();d.update({k:deepcopy(v) for k,v in config.items() if k in d})
    if not isinstance(d["name"],str) or not 1<=len(d["name"].strip())<=160:raise ValueError("Enter an exercise name of 1–160 characters.")
    d["name"]=d["name"].strip()
    for k,values in (("strategy",STRATEGIES),("scenario",SCENARIOS)):
        if not isinstance(d[k],str) or d[k] not in values:raise ValueError(f"Unknown {k}.")
    for k,lo,hi in (("seed",0,2**32-1),("steps",1,MAX_STEPS),("interval_minutes",1,120),("organisations_per_sector",1,8),("severity",1,5)):
        d[k]=_num(d[k],k,lo,hi,True)
    d["require_approval"]=_bool(d["require_approval"],"Require human decisions")
    d["resource_scale"]=_num(d["resource_scale"],"Resource scale",.25,3)
    d["uncertainty"]=_num(d["uncertainty"],"Uncertainty",0,2)
    overrides=d["organisations"]
    if not isinstance(overrides,list) or len(overrides)>64:raise ValueError("Organisation overrides must be a list of at most 64 entries.")
    valid_ids={f"{code}-{i+1:02d}" for _,_,_,code,_ in SECTORS for i in range(d["organisations_per_sector"])}
    seen=set();norm=[]
    for o in overrides:
        if not isinstance(o,dict) or not isinstance(o.get("id"),str) or o["id"] not in valid_ids or o["id"] in seen:raise ValueError("Organisation overrides must use unique generated organisation IDs.")
        seen.add(o["id"]);v={"id":o["id"]}
        for k,lo,hi in (("staff",1,500),("capacity",1,2000),("resource",0,500),("reserve",0,500),("priority",1,5),("demand",0,2000)):
            if k in o:v[k]=_num(o[k],k,lo,hi,True)
        norm.append(v)
    d["organisations"]=norm
    return d

def _organisations(config):
    """Separate semantic RNG streams keep organisation baselines invariant across strategy choices."""
    result=[];seed=config["seed"];overrides={o["id"]:o for o in config["organisations"]}
    for sector,en,ar,code,priority in SECTORS:
        for i in range(config["organisations_per_sector"]):
            oid=f"{code}-{i+1:02d}";r=_rng(seed,"organisation",oid)
            staff=r.randint(10,30);capacity=staff*3+r.randint(0,15)
            resource=max(1,round(staff*r.uniform(.42,1.8)*config["resource_scale"]))
            reserve=max(1,round(resource*.45));demand=round(capacity*r.uniform(.72,.96))
            o=dict(id=oid,name=f"Fictional {en} unit {i+1:02d}",name_ar=f"وحدة افتراضية {ar} {i+1:02d}",
              sector=sector,sector_name=en,sector_ar=ar,staff=staff,capacity=capacity,
              resource=resource,reserve=reserve,priority=priority,demand=demand)
            o.update(overrides.get(oid,{}))
            # If user sets resource alone, existing reserve must fit. Do not silently
            # adjust a conflicting explicit reserve/demand override.
            if "reserve" not in overrides.get(oid,{}):o["reserve"]=min(o["resource"],o["reserve"])
            if "demand" not in overrides.get(oid,{}):o["demand"]=min(o["capacity"],o["demand"])
            if o["reserve"]>o["resource"]:raise ValueError(f"{oid}: reserve cannot exceed initial support units.")
            if o["demand"]>o["capacity"]:raise ValueError(f"{oid}: demand cannot exceed nominal capacity.")
            o.update(resource_initial=o["resource"],availability=100.0,staff_availability=100.0,resource_access=100.0,
                     coordination_delay=0,backlog=0,recovered=0,generated_work=0,affected=False,disruptions=0,
                     service_loss=0.0,service_delivered=o["demand"],recovery_capacity=0.0,last_recovery=0,
                     first_affected_tick=None,first_recovered_tick=None,recovery_duration_minutes=None)
            result.append(o)
    return result

def _schedule(config,orgs):
    """Precomputed exogenous abstract workload schedule independent of strategy."""
    steps=config["steps"];seed=config["seed"];scenario=config["scenario"]
    types=("service_disruption","supply_shortage","staff_shortage","communications","third_party","natural_disaster")
    # Event density grows conservatively with horizon, bounded by 20 waves.
    waves=min(20,max(2,ceil(steps/6)))
    ticks=sorted({min(steps,max(1,1+round(i*(steps-1)/max(1,waves-1)))) for i in range(waves)})
    result=[];seq=0
    for tick in ticks:
        rng=_rng(seed,"wave",tick,scenario)
        number=min(len(orgs),max(2,round(len(orgs)*(.13 if scenario!="combined" else .30))))
        chosen=rng.sample(sorted(o["id"] for o in orgs),number)
        for oid in chosen:
            r=_rng(seed,"disruption",oid,tick,scenario)
            kind=r.choice(types) if scenario in ("balanced","combined") else scenario
            variation=1+(r.uniform(-.30,.30)*config["uncertainty"])
            seq+=1
            result.append(dict(id=f"DIS-{seq:04d}",tick=tick,org_id=oid,type=kind,
               severity=config["severity"],variation=round(max(.4,variation),6)))
    return result

def _relationships(config,orgs):
    """One random abstract cross-sector support relation per fictional recipient.
    Not a service dependency graph of any actual organisation or sector."""
    out=[]
    for i,o in enumerate(orgs):
        candidates=sorted(x["id"] for x in orgs if x["sector"]!=o["sector"])
        donor=_rng(config["seed"],"fictional support relationship",o["id"]).choice(candidates)
        out.append(dict(id=f"REL-{i+1:04d}",from_id=donor,to_id=o["id"],kind="fictional_support",
                        status="available",unavailable_until=None))
    return out

def _available_throughput(o):
    # Abstract work units/step, support remains durable, not consumed.
    staff=o["staff"]*o["staff_availability"]/100
    accessible=o["resource"]*o["resource_access"]/100
    return max(0.0,min(staff*1.8,accessible*1.5,o["capacity"]*.50))

def _availability(o):
    # Synthetic service capacity impact of pending recovery work and temporary
    # staffing constraint; no real service performance or dependencies inferred.
    backlog_loss=min(.95,o["backlog"]/max(1,o["capacity"]*2.5))
    staff_factor=.4+.6*o["staff_availability"]/100
    v=max(0.0,min(100.0,100*(1-backlog_loss)*staff_factor))
    o["availability"]=round(v,3)
    o["service_delivered"]=round(min(o["demand"],o["capacity"]*v/100),3)
    o["service_loss"]=round(100-v,3)
    o["recovery_capacity"]=round(_available_throughput(o),3)

def _metrics(s):
    orgs=s["organisations"];base=sum(o["capacity"] for o in orgs)
    availability=mean(o["availability"] for o in orgs)
    resilience=sum(o["availability"]*o["capacity"] for o in orgs)/base
    generated=sum(o["generated_work"] for o in orgs);done=sum(o["recovered"] for o in orgs)
    backlog=sum(o["backlog"] for o in orgs);requests=s["requests"];transfers=s["transfers"]
    approved=[q for q in requests if q["status"]=="approved"];rejected=[q for q in requests if q["status"]=="rejected"]
    pending=[q for q in requests if q["status"]=="pending"];total_resource=sum(o["resource"] for o in orgs)
    loss=s["cumulative_service_loss"]/s["tick"] if s["tick"] else 0.0
    utilisation=100*s["cumulative_recovered_work"]/s["cumulative_recovery_capacity"] if s["cumulative_recovery_capacity"] else 0.0
    duration=[o.get("recovery_duration_minutes") for o in orgs if o.get("recovery_duration_minutes") is not None]
    affected=sum(o["affected"] for o in orgs);recovered=sum(o["affected"] and o["backlog"]==0 and o["availability"]>=99.99 for o in orgs)
    return dict(resilience=round(resilience,3),availability=round(availability,3),
      recovery_rate=round(100*done/generated,3) if generated else 100.0,avg_service_loss=round(loss,3),
      unmet_demand=backlog,total_backlog=backlog,resource_total=total_resource,
      resource_conserved=total_resource==s["initial_total_resources"],transfers=len(transfers),
      transferred_units=sum(t["amount"] for t in transfers),requests=len(requests),
      approved_requests=len(approved),rejected_requests=len(rejected),pending_requests=len(pending),
      mean_wait_minutes=round(mean((q["resolved_tick"]-q["requested_tick"])*s["config"]["interval_minutes"] for q in approved),3) if approved else 0.0,
      affected_organisations=affected,recovered_organisations=recovered,
      disparity=round(max(o["availability"] for o in orgs)-min(o["availability"] for o in orgs),3),
      coordination_efficiency=round(100*(len(approved)+len(rejected))/len(requests),3) if requests else 0.0,
      coordination_observed=bool(requests),mean_wait_observed=bool(approved),
      resource_utilisation=round(min(100,utilisation),3),generated_work=generated,recovered_work=done,
      service_shortfall=round(sum(o["demand"]-o["service_delivered"] for o in orgs),3),
      mean_recovery_minutes=round(mean(duration),3) if duration else None,
      recovery_duration_count=len(duration),recovery_duration_censored=affected-len(duration),
      recovery_duration_observed=bool(duration),relationships_unavailable=sum(x["status"]=="unavailable" for x in s.get("relationships",[])))


ASSUMPTIONS=[
 "All organisations, services, staff and support units are fictional. No locations, operational infrastructure, real dependency map or records.",
 "Support resources are durable abstract units. Transfers conserve the total; staffing is not transferred, and workload processing does not consume resources.",
 "Service availability is an illustrative backlog/staffing formula, not a calibrated or actual service-level indicator.",
 "Recovery capacity per step is the minimum of available staff, accessible support units, and nominal capacity limits.",
 "Disruptions are generic exogenous workloads generated from the seed; policy choices do not alter their schedule, allowing conditional comparison.",
 "Seeded cross-sector fictional support relations are not actual service dependencies. Third-party events temporarily limit one synthetic assistance relationship.",
 "Mean observed recovery minutes covers first fully restored episodes only; unresolved first episodes are right-censored and excluded. No recovery observations yields null.",
 "Resource scaling changes initial support and reserve; uncertainty changes bounded synthetic disruption magnitude and staffing-related constraints.",
 "Strategies differ by eligibility, priority ordering, donor surplus and simulated coordination wait. These are fictional governance policies, not actual procedures.",
 "Automatic transfer when manual approval is off is only a hypothetical simulation rule. Human decisions inside the exercise never authorise real actions.",
 "Workload, service loss, resource use and resilience indicators are conditional on assumptions; no real national risk or readiness findings.",
]

class Simulation:
    """Step-able, JSON-serialisable experiment; no wall-clock or external side effects."""
    def __init__(self,config=None,state=None,record_history=True):
        self.record_history=bool(record_history)
        if state is not None:
            self.state=deepcopy(state)
            if not isinstance(self.state,dict):raise ValueError("Saved state must be an object.")
            self.state["config"]=validate(self.state.get("config"))
            # Additive migration for earlier local 1.0 state lacking new fields.
            if "relationships" not in self.state and isinstance(self.state.get("organisations"),list):
                self.state["relationships"]=_relationships(self.state["config"],self.state["organisations"])
            for o in self.state.get("organisations",[]):
                if "first_affected_tick" not in o:
                    o["first_affected_tick"]=next((e["tick"] for e in self.state.get("events",[]) if e.get("type")=="disruption" and e.get("org_id")==o["id"]),None)
                    o["first_recovered_tick"]=None
                    o["recovery_duration_minutes"]=None
                    if o["first_affected_tick"] is not None:
                        for h in self.state.get("history",[]):
                            prev=next((x for x in h.get("organisations",[]) if x.get("id")==o["id"]),None)
                            if h["tick"]>=o["first_affected_tick"] and prev and prev["backlog"]==0 and prev["availability"]>=99.99:
                                o["first_recovered_tick"]=h["tick"]
                                o["recovery_duration_minutes"]=(h["tick"]-o["first_affected_tick"]+1)*self.state["config"]["interval_minutes"]
                                break
            self._validate_saved()
            return
        cfg=validate(config);orgs=_organisations(cfg)
        self.state=dict(engine_version=VERSION,config=cfg,status="ready",tick=0,time_minutes=0,
          organisations=orgs,relationships=_relationships(cfg,orgs),requests=[],transfers=[],events=[],decisions=[],history=[],scheduled_events=_schedule(cfg,orgs),
          initial_total_resources=sum(o["resource"] for o in orgs),cumulative_service_loss=0.0,
          cumulative_recovered_work=0,cumulative_recovery_capacity=0.0,metrics={},assumptions=list(ASSUMPTIONS))
        self._refresh()

    @classmethod
    def from_state(cls,state):return cls(state=state)

    def _validate_saved(self):
        s=self.state
        required=("organisations","requests","transfers","events","decisions","history","scheduled_events","initial_total_resources",
                  "cumulative_service_loss","cumulative_recovered_work","cumulative_recovery_capacity","metrics")
        if any(k not in s for k in required):raise ValueError("Saved simulation state is incomplete.")
        if s.get("engine_version")!=VERSION:raise ValueError("Saved state engine version is unsupported.")
        tick=_num(s.get("tick"),"Saved tick",0,s["config"]["steps"],True)
        if s.get("time_minutes")!=tick*s["config"]["interval_minutes"]:raise ValueError("Saved simulation time is inconsistent.")
        if s.get("status") not in ("ready","paused","running","completed"):raise ValueError("Saved simulation status invalid.")
        if not isinstance(s["organisations"],list) or len(s["organisations"])!=len(SECTORS)*s["config"]["organisations_per_sector"]:raise ValueError("Saved organisation set invalid.")
        expect={o["id"] for o in _organisations(s["config"])}
        if {o.get("id") for o in s["organisations"]}!=expect:raise ValueError("Saved organisation identifiers invalid.")
        if not isinstance(s["history"],list) or len(s["history"])>MAX_STEPS+1:raise ValueError("Saved history invalid.")
        for k in ("requests","transfers","events","decisions","scheduled_events"):
            if not isinstance(s[k],list) or len(s[k])>200000:raise ValueError("Saved simulation records invalid.")
        self._invariants()

    def _invariants(self):
        s=self.state
        try:
            total=sum(o["resource"] for o in s["organisations"])
            if total!=s["initial_total_resources"]:raise ValueError("Support-unit conservation failed.")
            for o in s["organisations"]:
                if type(o["resource"]) is not int or o["resource"]<0 or o["reserve"]<0 or o["backlog"]<0:
                    raise ValueError("Negative or fractional resource inventory/workload.")
                if o["generated_work"]!=o["recovered"]+o["backlog"]:
                    raise ValueError("Generated recovery work is not conserved.")
                if not 0<=o["availability"]<=100:raise ValueError("Invalid availability value.")
        except KeyError:raise ValueError("Saved organisation fields missing.") from None

    def _org(self,id):
        if not isinstance(id,str):raise ValueError("Organisation identifier must be text.")
        result=next((o for o in self.state["organisations"] if o["id"]==id),None)
        if result is None:raise ValueError("Unknown fictional organisation.")
        return result

    def _emit(self,type,org,message,message_ar,severity="info",**extra):
        s=self.state;ev=dict(id=f"EVT-{len(s['events'])+1:06d}",tick=s["tick"],time_minutes=s["time_minutes"],
          type=type,org_id=org["id"],sector=org["sector"],message=message,message_ar=message_ar,severity=severity,**extra)
        s["events"].append(ev);return ev

    def _disruption(self,event):
        s=self.state;o=self._org(event["org_id"])
        kind=event["type"];severity=event["severity"];variation=event["variation"]
        factor={"service_disruption":1.0,"supply_shortage":.8,"resource_limit":.8,"staff_shortage":.75,
                "communications":.6,"third_party":.9,"natural_disaster":1.3}[kind]
        work=max(1,round(o["capacity"]*(.30+.22*severity)*factor*variation))
        o["backlog"]+=work;o["generated_work"]+=work;o["affected"]=True;o["disruptions"]+=1
        if o["first_affected_tick"] is None:o["first_affected_tick"]=s["tick"]
        if kind in ("staff_shortage","natural_disaster"):
            o["staff_availability"]=max(30.0,min(o["staff_availability"],100-(8+severity*6)*variation))
        if kind in ("supply_shortage","resource_limit","third_party","natural_disaster"):
            o["resource_access"]=max(30.0,min(o["resource_access"],100-(9+severity*6)*variation))
        if kind in ("communications","third_party","natural_disaster"):
            o["coordination_delay"]=max(o["coordination_delay"],min(5,ceil(severity*variation/2)))
        if kind=="third_party":
            relations=[r for r in s["relationships"] if r["to_id"]==o["id"]]
            if relations:
                relation=relations[0]
                relation["status"]="unavailable";relation["unavailable_until"]=max(relation["unavailable_until"] or 0,s["tick"]+max(1,o["coordination_delay"]))
                self._emit("relationship_unavailable",o,"A fictional support relation is temporarily unavailable; alternate support may be considered.",
                   "علاقة دعم افتراضية غير متاحة مؤقتا؛ يمكن النظر في دعم بديل.","warning",
                   relationship_id=relation["id"],unavailable_until=relation["unavailable_until"])
        _availability(o)
        en,ar=SCENARIO_LABELS[kind]
        self._emit("disruption",o,f"{en}: {work} fictional recovery work units added.",
          f"{ar}: تمت إضافة {work} وحدات عمل استعادة افتراضية.","high" if severity>=4 else "warning",
          disruption_id=event["id"],work_units=work,scenario=kind)

    def _relationship_blocked(self,from_id,to_id):
        return any(r["from_id"]==from_id and r["to_id"]==to_id and r["status"]=="unavailable" for r in self.state["relationships"])

    def _restore_relationships(self):
        s=self.state
        for r in s["relationships"]:
            if r["status"]=="unavailable" and r["unavailable_until"]<=s["tick"]:
                r["status"]="available";r["unavailable_until"]=None
                self._emit("relationship_restored",self._org(r["to_id"]),"Fictional support relationship restored.",
                   "تمت استعادة علاقة الدعم الافتراضية.",relationship_id=r["id"])

    @staticmethod
    def _surplus(org):
        # Protect local reserve and enough support for a donor's current
        # backlog (illustrative 4-step local workload horizon).
        need=ceil(org["backlog"]/max(.01,4*1.5*org["resource_access"]/100))
        return max(0,org["resource"]-max(org["reserve"],need))

    def _reserved_pending(self,id):
        return sum(q["amount"] for q in self.state["requests"] if q["status"]=="pending" and q["from_id"]==id)

    def _need(self,o):
        local=_available_throughput(o)
        if o["backlog"]<=max(3,local*1.5):return 0
        target=min(o["staff"]*o["staff_availability"]/100*1.8,o["capacity"]*.50,o["backlog"]/2)
        required=ceil(target/max(.01,1.5*o["resource_access"]/100))
        return max(0,min(12,required-o["resource"]))

    def _request_support(self):
        s=self.state;strategy=s["config"]["strategy"]
        if strategy=="independent":return
        orgs=s["organisations"]
        if strategy=="decentralised":
            recipients=sorted(orgs,key=lambda o:o["id"])
        elif strategy=="cooperative":
            recipients=sorted(orgs,key=lambda o:(-o["priority"],o["availability"],-o["backlog"],o["id"]))
        else:recipients=sorted(orgs,key=lambda o:(-o["priority"],-o["backlog"],o["id"]))
        existing={q["to_id"] for q in s["requests"] if q["status"]=="pending"}
        for o in recipients:
            need=self._need(o)
            if need<=0 or o["id"] in existing:continue
            eligible=[]
            for donor in orgs:
                same=donor["sector"]==o["sector"]
                if donor["id"]==o["id"] or (strategy=="decentralised" and not same) or self._relationship_blocked(donor["id"],o["id"]):continue
                spare=self._surplus(donor)-self._reserved_pending(donor["id"])
                if spare<=0:continue
                eligible.append((donor,spare,same))
            if not eligible:
                # No request is accepted when no resource donor is available.
                # The recipient remains visibly backlogged and can retry next tick.
                continue
            if strategy=="hybrid":
                donor,spare,same=min(eligible,key=lambda x:(not x[2],-x[1],x[0]["backlog"],x[0]["id"]))
            elif strategy=="cooperative":
                donor,spare,same=min(eligible,key=lambda x:(-x[1],x[0]["priority"],x[0]["backlog"],x[0]["id"]))
            elif strategy=="centralised":
                donor,spare,same=min(eligible,key=lambda x:(-x[1],x[0]["backlog"],x[0]["id"]))
            else:
                donor,spare,same=min(eligible,key=lambda x:(x[0]["backlog"],-x[1],x[0]["id"]))
            amount=min(need,spare)
            base_wait={"centralised":2,"decentralised":1,"hybrid":1 if same else 2,"cooperative":0}[strategy]
            wait=base_wait+max(o["coordination_delay"],donor["coordination_delay"])
            route="same-sector" if same else "cross-sector"
            reason=f"{route} assistance: {o['backlog']} recovery work units, priority {o['priority']}, donor surplus {spare}; reserve protected."
            reason_ar=f"دعم {('داخل القطاع' if same else 'عبر القطاعات')}: {o['backlog']} وحدة عمل، الأولوية {o['priority']}، فائض المانح {spare}."
            request=dict(id=f"REQ-{len(s['requests'])+1:06d}",from_id=donor["id"],to_id=o["id"],
                from_name=donor["name"],to_name=o["name"],amount=amount,transferred=0,status="pending",decision=None,
                requested_tick=s["tick"],requested_time=s["time_minutes"],due_tick=s["tick"]+wait,resolved_tick=None,
                priority=o["priority"],route=route,reason=reason,reason_ar=reason_ar,
                human_approval_required=s["config"]["require_approval"])
            s["requests"].append(request);existing.add(o["id"])
            self._emit("request",o,f"Requested {amount} fictional support units from {donor['id']}. {reason}",
              f"طلب {amount} وحدات دعم افتراضية من {donor['id']}. {reason_ar}","warning",request_id=request["id"],amount=amount)

    def _transfer(self,donor,recipient,amount,reason,source,request_id=None):
        s=self.state
        if donor["id"]==recipient["id"] or amount<=0 or amount>donor["resource"]-donor["reserve"]:
            raise ValueError("Transfer must be positive and cannot breach donor's protected reserve.")
        if self._relationship_blocked(donor["id"],recipient["id"]):raise ValueError("This fictional support relationship is temporarily unavailable.")
        before=donor["resource"]+recipient["resource"]
        donor["resource"]-=amount;recipient["resource"]+=amount
        if donor["resource"]+recipient["resource"]!=before:raise RuntimeError("Resource transfer conservation failed.")
        row=dict(id=f"TRF-{len(s['transfers'])+1:06d}",from_id=donor["id"],to_id=recipient["id"],from_name=donor["name"],to_name=recipient["name"],
          amount=amount,tick=s["tick"],time_minutes=s["time_minutes"],reason=reason,source=source,request_id=request_id)
        s["transfers"].append(row);_availability(donor);_availability(recipient)
        self._emit("transfer",recipient,f"{amount} fictional support units transferred from {donor['id']}; inventory conserved.",
          f"تم تحويل {amount} وحدات دعم افتراضية من {donor['id']} مع الحفاظ على المخزون.","info",transfer_id=row["id"],amount=amount)
        return row

    def _resolve(self,q,decision,amount,source,reason):
        s=self.state
        if q["status"]!="pending":raise ValueError("This assistance request is already resolved.")
        if decision=="reject":
            q.update(status="rejected",decision="reject",resolved_tick=s["tick"],transferred=0,decision_source=source,decision_reason=reason)
        else:
            donor=self._org(q["from_id"]);recipient=self._org(q["to_id"])
            available=self._surplus(donor)
            if amount is None:amount=min(q["amount"],available)
            if not 1<=amount<=min(q["amount"],available):raise ValueError("Approval amount exceeds the request or current safe donor surplus.")
            self._transfer(donor,recipient,amount,reason,source,q["id"])
            q.update(status="approved",decision="approve" if amount==q["amount"] else "partial",
              transferred=amount,resolved_tick=s["tick"],decision_source=source,decision_reason=reason)
        s["decisions"].append(dict(id=f"DEC-{len(s['decisions'])+1:06d}",type="request_decision",tick=s["tick"],time_minutes=s["time_minutes"],
          request_id=q["id"],decision=q["decision"],source=source,amount=q["transferred"],reason=reason))
        self._emit("decision",self._org(q["to_id"]),f"Request {q['id']} resolved: {q['decision']} ({source}). {reason}",
          f"حسم الطلب {q['id']}: {('رفض' if q['decision']=='reject' else 'موافقة افتراضية')}.","info",request_id=q["id"])

    def _auto_resolve(self):
        s=self.state;strategy=s["config"]["strategy"]
        if s["config"]["require_approval"] or strategy=="independent":return
        pending=[q for q in s["requests"] if q["status"]=="pending" and q["due_tick"]<=s["tick"]]
        if strategy=="decentralised":
            pending.sort(key=lambda q:(q["requested_tick"],q["id"]))
        else:
            # Priorities can be changed by a human during the exercise.
            pending.sort(key=lambda q:(-self._org(q["to_id"])["priority"],q["requested_tick"],q["id"]))
        limit={"centralised":3,"decentralised":len(s["organisations"]),"hybrid":5,"cooperative":8}[strategy]
        for q in pending[:limit]:
            donor=self._org(q["from_id"])
            n=min(q["amount"],self._surplus(donor))
            if self._relationship_blocked(q["from_id"],q["to_id"]):self._resolve(q,"reject",None,"simulation_policy","Fictional support relationship temporarily unavailable.")
            elif n<=0:self._resolve(q,"reject",None,"simulation_policy","Donor no longer has safe surplus.")
            else:self._resolve(q,"approve",n,"simulation_policy","Hypothetical policy allocation; reserve and resource conservation enforced.")


    def _record_history(self):
        s=self.state
        rec=dict(tick=s["tick"],time_minutes=s["time_minutes"],status=s["status"],
                 organisations=deepcopy(s["organisations"]),relationships=deepcopy(s["relationships"]),metrics=deepcopy(s["metrics"]),
                 events=[deepcopy(e) for e in s["events"] if e["tick"]==s["tick"]],
                 transfers=[deepcopy(t) for t in s["transfers"] if t["tick"]==s["tick"]],
                 pending_requests=s["metrics"]["pending_requests"],
                 cumulative_service_loss=s["cumulative_service_loss"],
                 cumulative_recovered_work=s["cumulative_recovered_work"],
                 cumulative_recovery_capacity=s["cumulative_recovery_capacity"])
        if s["history"] and s["history"][-1]["tick"]==s["tick"]:s["history"][-1]=rec
        else:s["history"].append(rec)

    def _refresh(self):
        self._invariants()
        self.state["metrics"]=_metrics(self.state)
        if self.record_history:self._record_history()

    def snapshot(self):
        return deepcopy(self.state)

    def _advance(self):
        s=self.state;cfg=s["config"]
        if s["tick"]>=cfg["steps"]:
            s["status"]="completed";self._refresh();return
        s["tick"]+=1;s["time_minutes"]=s["tick"]*cfg["interval_minutes"]
        s["status"]="running"
        self._restore_relationships()
        for e in s["scheduled_events"]:
            if e["tick"]==s["tick"]:self._disruption(e)
        self._request_support();self._auto_resolve()
        for o in s["organisations"]:
            capacity=_available_throughput(o);work=min(o["backlog"],int(capacity))
            o["last_recovery"]=work;o["backlog"]-=work;o["recovered"]+=work
            s["cumulative_recovered_work"]+=work;s["cumulative_recovery_capacity"]+=capacity
            o["staff_availability"]=min(100.0,o["staff_availability"]+6)
            o["resource_access"]=min(100.0,o["resource_access"]+8)
            o["coordination_delay"]=max(0,o["coordination_delay"]-1)
            _availability(o)
            if o["first_affected_tick"] is not None and o["first_recovered_tick"] is None and o["backlog"]==0 and o["availability"]>=99.99:
                o["first_recovered_tick"]=s["tick"]
                o["recovery_duration_minutes"]=(s["tick"]-o["first_affected_tick"]+1)*cfg["interval_minutes"]
            if work and o["backlog"]==0:
                self._emit("recovery",o,f"Fictional recovery workload cleared ({o['recovered']} cumulative work units).",
                   f"تمت معالجة عبء الاستعادة الافتراضي ({o['recovered']} وحدة عمل تراكمية).")
        base=sum(o["capacity"] for o in s["organisations"])
        weighted=sum(o["availability"]*o["capacity"] for o in s["organisations"])/base
        s["cumulative_service_loss"]+=100-weighted
        s["status"]="completed" if s["tick"]>=cfg["steps"] else "paused"
        self._refresh()

    def step(self):
        """Advance one interval, including when a hypothetical decision is pending."""
        self._advance()
        return self.snapshot()

    def run(self,steps=None):
        """Advance until horizon or a pending human review; no wall-clock execution."""
        s=self.state;limit=s["config"]["steps"]-s["tick"]
        if steps is not None:limit=min(limit,_num(steps,"Steps",1,MAX_STEPS,True))
        for _ in range(limit):
            if s["config"]["require_approval"] and any(q["status"]=="pending" for q in s["requests"]):
                s["status"]="paused";self._refresh();break
            self._advance()
        return self.snapshot()

    def pause(self):
        if self.state["status"]!="completed":self.state["status"]="paused"
        self._refresh();return self.snapshot()

    def decide(self,request_id,decision,amount=None):
        """Human decision simulation only: approve / partial / reject a pending request."""
        s=self.state;q=next((q for q in s["requests"] if q["id"]==request_id),None)
        if q is None:raise ValueError("Unknown assistance request.")
        if not isinstance(decision,str) or decision not in ("approve","partial","reject"):raise ValueError("Decision must be approve, partial, or reject.")
        if amount is not None:amount=_num(amount,"Approval amount",1,q["amount"],True)
        if decision=="partial" and amount is None:raise ValueError("Enter a partial approval amount.")
        if decision=="partial" and amount>=q["amount"]:raise ValueError("Partial approval must be smaller than the requested amount.")
        if decision=="reject" and amount is not None:raise ValueError("A rejected request cannot specify a transfer amount.")
        self._resolve(q,decision,amount,"human","Explicit exercise user decision; no real authority or operational action.")
        self._refresh();return self.snapshot()

    def reallocate(self,from_id,to_id,amount):
        """A human-directed fictional transfer with reserve and conservation checks."""
        s=self.state;donor=self._org(from_id);recipient=self._org(to_id)
        amount=_num(amount,"Reallocation amount",1,10000,True)
        reason="Explicit exercise reallocation; donor reserve protected, no real resources moved."
        t=self._transfer(donor,recipient,amount,reason,"human")
        s["decisions"].append(dict(id=f"DEC-{len(s['decisions'])+1:06d}",type="reallocation",tick=s["tick"],time_minutes=s["time_minutes"],
          transfer_id=t["id"],from_id=from_id,to_id=to_id,amount=amount,decision="reallocate",source="human",reason=reason))
        self._refresh();return self.snapshot()

    def set_priority(self,org_id,priority):
        s=self.state;o=self._org(org_id);priority=_num(priority,"Priority",1,5,True);before=o["priority"]
        o["priority"]=priority
        for q in s["requests"]:
            if q["status"]=="pending" and q["to_id"]==org_id:q["priority"]=priority
        s["decisions"].append(dict(id=f"DEC-{len(s['decisions'])+1:06d}",type="priority",tick=s["tick"],time_minutes=s["time_minutes"],
          org_id=org_id,old_priority=before,priority=priority,decision="set_priority",source="human",
          reason="Explicit exercise priority change applies to subsequent allocations."))
        self._emit("priority",o,f"Exercise priority changed {before} → {priority}.",f"تغيرت أولوية التمرين من {before} إلى {priority}.")
        self._refresh();return self.snapshot()

    def replay(self,step):
        """Read-only reconstruction of recorded tick; does not rewind the live model."""
        s=self.state;tick=_num(step,"Replay tick",0,s["tick"],True)
        rec=next((h for h in s["history"] if h["tick"]==tick),None)
        if rec is None:raise ValueError("Requested tick was not recorded.")
        requests=[]
        for q in s["requests"]:
            if q["requested_tick"]>tick:continue
            q=deepcopy(q)
            if q["resolved_tick"] is not None and q["resolved_tick"]>tick:
                q.update(status="pending",resolved_tick=None,decision=None,transferred=0)
                q.pop("decision_source",None);q.pop("decision_reason",None)
            # Restore historical priority of the recipient, rather than latest.
            q["priority"]=next(o["priority"] for o in rec["organisations"] if o["id"]==q["to_id"])
            requests.append(q)
        return deepcopy(dict(engine_version=VERSION,config=s["config"],status="replay",tick=tick,
          time_minutes=rec["time_minutes"],organisations=rec["organisations"],relationships=rec.get("relationships",_relationships(s["config"],rec["organisations"])),metrics=rec["metrics"],
          requests=requests,events=[e for e in s["events"] if e["tick"]<=tick],transfers=[t for t in s["transfers"] if t["tick"]<=tick],
          decisions=[d for d in s["decisions"] if d["tick"]<=tick],history=[h for h in s["history"] if h["tick"]<=tick],
          scheduled_events=s["scheduled_events"],initial_total_resources=s["initial_total_resources"],
          cumulative_service_loss=rec["cumulative_service_loss"],cumulative_recovered_work=rec["cumulative_recovered_work"],
          cumulative_recovery_capacity=rec["cumulative_recovery_capacity"],assumptions=s["assumptions"]))

def simulate(config=None):
    """Return a final snapshot, or an earlier paused snapshot if user review is required."""
    return Simulation(config).run()

def simulate_metrics(config=None):
    """Identical simulation metrics without retaining historical snapshots."""
    return Simulation(config,record_history=False).run()["metrics"]

def compare(config=None,strategies=None):
    """Same-seed strategy comparison; all exogenous disruption schedules identical."""
    cfg=validate(config)
    strategies=list(STRATEGIES) if strategies is None else strategies
    if not isinstance(strategies,list) or not 1<=len(strategies)<=len(STRATEGIES) or any(not isinstance(x,str) or x not in STRATEGIES for x in strategies) or len(set(strategies))!=len(strategies):
        raise ValueError("Select distinct supported strategies.")
    outcomes=[]
    for strategy in strategies:
        r=simulate(dict(cfg,strategy=strategy))
        outcomes.append(dict(strategy=strategy,tick=r["tick"],status=r["status"],metrics=r["metrics"]))
    return dict(seed=cfg["seed"],config=cfg,strategies=outcomes,results=outcomes,
       methodology="Same baseline and exogenous workload schedule; hypothetical policies only. If human approval is enabled, a result may pause before the horizon.")

def initial_state(config=None):
    return Simulation(config).snapshot()

def step(state):
    return Simulation.from_state(state).step()
