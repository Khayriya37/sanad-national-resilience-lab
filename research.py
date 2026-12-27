"""SANAD fictional research aggregation. Standard library only, no network.

The same derived seed set is supplied to every model strategy. This is a
paired-seed comparison, not proof that every internal random draw is shared.
Confidence intervals are descriptive Student-t intervals for the mean.
"""
from __future__ import annotations
import copy
import csv
import io
import math
import random
import statistics
from typing import Any

STRATEGIES=("centralised","decentralised","hybrid","independent","cooperative")
STRATEGY_LABELS={
    "centralised":("Centralised","مركزية"),"decentralised":("Decentralised","لامركزية"),
    "hybrid":("Hybrid","هجينة"),"independent":("Independent","مستقلة"),
    "cooperative":("Cooperative","تعاونية"),
}
METRICS={
    "availability":("Mean availability","متوسط التوفر","%"),
    "resilience":("Model resilience indicator","مؤشر المرونة النموذجي","%"),
    "recovery_rate":("Disruption work cleared","العمل التعافي المنجز","%"),
    "mean_recovery_minutes":("Mean first recovery duration (completed only)","متوسط مدة التعافي الأول (للحالات المكتملة فقط)","min"),
    "recovery_duration_count":("Organisations with observed first recovery","المؤسسات ذات التعافي الأول المرصود","count"),
    "recovery_duration_censored":("Organisations with censored first recovery","المؤسسات ذات التعافي الأول غير المكتمل عند نهاية الرصد","count"),
    "recovery_duration_observed":("Trial has at least one observed first recovery (fraction of trials)","التجارب ذات تعاف أول مرصود واحد على الأقل (نسبة)","fraction"),
    "recovery_observation_fraction":("Share of affected organisations with observed first recovery","حصة المؤسسات المتأثرة ذات تعاف أول مرصود","fraction"),
    "disparity":("Availability disparity (fairness proxy, lower is narrower)","تفاوت التوفر (مؤشر إنصاف تقريبي؛ الأقل أضيق)","pp"),
    "fairness_proxy":("Availability parity proxy (100 minus disparity)","مؤشر تكافؤ التوفر (100 ناقص التفاوت)","/100"),
    "transferred_units":("Transferred units (coordination overhead proxy)","الوحدات المنقولة (مؤشر عبء التنسيق)","units"),
    "transfers":("Transfer count","عدد عمليات النقل","count"),
    "unmet_demand":("Final unmet work demand","الطلب غير المستوفى النهائي","units"),
    "mean_wait_minutes":("Mean approved-request decision wait","متوسط انتظار القرار للطلبات المقبولة","min"),
    "coordination_efficiency":("Resolution share","نسبة حسم الطلبات","%"),
    "resource_utilisation":("Model resource utilisation","استخدام الموارد النموذجي","%"),
    "avg_service_loss":("Average model service loss","متوسط فقد الخدمة في النموذج","%"),
    "generated_work":("Generated disruption work","العمل التعطلي المتولد","units"),
    "recovered_work":("Recovered disruption work","العمل التعافي المنجز","units"),
    "service_shortfall":("Current service shortfall","عجز الخدمة الحالي","units"),
    "requests":("Request count","عدد الطلبات","count"),
    "approved_requests":("Approved requests","الطلبات المقبولة","count"),
    "rejected_requests":("Rejected requests","الطلبات المرفوضة","count"),
    "pending_requests":("Pending requests","الطلبات المعلقة","count"),
    "affected_organisations":("Organisations affected","المؤسسات المتأثرة","count"),
    "recovered_organisations":("Organisations recovered","المؤسسات المتعافية","count"),
    "resource_total":("Resource units","وحدات الموارد","units"),
}
PRIMARY=("availability","recovery_rate","mean_recovery_minutes","recovery_duration_count","recovery_duration_censored","recovery_observation_fraction","disparity","transferred_units","unmet_demand","mean_wait_minutes")
LIMITATIONS=[
    "All organisations, incidents, capacities, resource allocations and outputs are fictional. No actual Bahrain infrastructure or data.",
    "Student-t 95% intervals describe the simulated mean across replications under the specified assumptions; they are not forecasts of real-world uncertainty. They may extend beyond natural metric bounds.",
    "The model uses paired seeds, not necessarily identical internal random draws if policy branches execute differently.",
    "Availability disparity and parity are mathematical distribution proxies, not a legal, ethical or normative fairness determination.",
    "Transferred units and transfer count proxy coordination overhead; neither is the actual cost or burden of intervention.",
    "Decision wait measures resolved approved requests; it does not establish waiting time for censored pending or rejected requests.",
    "First recovery duration runs from an organisation’s first affected tick through its first fully restored tick, inclusive. Later episodes do not revise that duration. Censored organisations are excluded from the mean; zero observed completions gives null. Interpret duration only alongside observation/censoring counts and proportions.",
    "Comparisons use automatic decisions inside the fictional model only; human-approval pause is disabled for repeatable complete runs. This executes no real-world action.",
    "Sensitivity is one-factor-at-a-time, not a global sensitivity or causal analysis. No policy is validated, recommended for automatic execution or endorsed.",
]
LIMITATIONS_AR=[
    "جميع المؤسسات والحوادث والسعات وتخصيصات الموارد والمخرجات افتراضية ولا تستخدم أي بنية أو بيانات بحرينية حقيقية.",
    "فترات الثقة 95% بطريقة ستودنت تصف متوسط المحاكاة عبر التكرارات وفق الافتراضات وليس عدم اليقين الحقيقي. قد تتجاوز حدود المؤشر الطبيعية.",
    "يستخدم النموذج بذوراً مقترنة لكن ليس بالضرورة نفس السحوبات الداخلية عندما تختلف مسارات السياسات.",
    "تفاوت التوفر وتكافؤه مؤشرات توزيع رياضية وليست حكماً قانونياً أو أخلاقياً أو معيارياً للإنصاف.",
    "الوحدات المنقولة وعدد النقل مؤشرات لعبء التنسيق وليسا تكلفة فعلية أو عبئاً مثبتاً للتدخل.",
    "يقيس انتظار القرار الطلبات المقبولة والمحسومة ولا يثبت زمن انتظار الطلبات المعلقة أو المرفوضة.",
    "تمتد مدة التعافي الأول من أول خطوة زمنية للتأثر حتى أول خطوة تعاف كامل شاملة لها. لا تغير الحوادث اللاحقة هذه المدة. تُستبعد الحالات غير المكتملة من المتوسط ولا نتيجة عددية عند غياب تعاف مرصود. تُفسر المدة مع أعداد ونسب الرصد وعدم الاكتمال.",
    "تستخدم المقارنات قرارات تلقائية داخل النموذج الافتراضي فقط مع تعطيل التوقف للموافقة البشرية لضمان إكمال التجارب. لا تُنفذ أي إجراءات حقيقية.",
    "تحليل الحساسية يغيّر عاملاً واحداً في كل مرة وليس تحليلاً عالمياً أو إثباتاً سببياً. لا اعتماد أو تنفيذ آلي للسياسات.",
]
# Two-sided 95% Student-t critical values by degrees of freedom 1..30.
_T95=(0,12.706,4.303,3.182,2.776,2.571,2.447,2.365,2.306,2.262,
      2.228,2.201,2.179,2.160,2.145,2.131,2.120,2.110,2.101,2.093,
      2.086,2.080,2.074,2.069,2.064,2.060,2.056,2.052,2.048,2.045,2.042)

def _integer(value,label,low,high):
    if type(value) is not int or not low<=value<=high:
        raise ValueError(f"{label} must be an integer in [{low}, {high}].")
    return value

def _numeric(v):
    return float(v) if isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) else None

def _quantile(values,p):
    if not values:return None
    pos=(len(values)-1)*p
    lo=math.floor(pos);hi=math.ceil(pos)
    return values[lo]+(values[hi]-values[lo])*(pos-lo)

def interval(values):
    """Sample mean, two-sided Student-t 95% interval and linearly interpolated quantiles."""
    x=sorted(n for v in values if (n:=_numeric(v)) is not None)
    if not x:return {"n":0,"mean":None,"low":None,"high":None,"p50":None,"p95":None}
    n=len(x);mean=statistics.mean(x)
    if n>1:
        df=n-1
        # Cornish-Fisher expansion about the normal quantile beyond lookup table.
        z=1.959963984540054
        critical=_T95[df] if df<=30 else z+(z**3+z)/(4*df)+(5*z**5+16*z**3+3*z)/(96*df*df)
        margin=critical*statistics.stdev(x)/math.sqrt(n)
        low=mean-margin;high=mean+margin
    else:low=high=None
    return {"n":n,"mean":mean,"low":low,"high":high,"p50":_quantile(x,.5),"p95":_quantile(x,.95)}

def _seeds(seed,runs):
    rnd=random.Random(seed);out=[];seen=set()
    while len(out)<runs:
        x=rnd.getrandbits(32)
        if x not in seen:out.append(x);seen.add(x)
    return out

def _config(config):
    from simulation import default_config,validate
    if config is not None and not isinstance(config,dict):
        raise ValueError("Configuration must be an object.")
    base=default_config()
    if config:base.update(copy.deepcopy(config))
    return validate(base)

def _strategies(strategies):
    if strategies is None:return list(STRATEGIES)
    if not isinstance(strategies,(list,tuple)) or not strategies or len(strategies)>len(STRATEGIES):
        raise ValueError("Choose one or more model strategies.")
    if any(not isinstance(s,str) or s not in STRATEGIES for s in strategies):
        raise ValueError("Unknown model strategy.")
    if len(set(strategies))!=len(strategies):raise ValueError("Duplicate strategy.")
    return list(strategies)

def _row(metrics, strategy, seed, trial):
    if not isinstance(metrics,dict):raise ValueError("Simulation did not return metrics.")
    row={"strategy":strategy,"seed":seed,"trial":trial}
    for k in METRICS:
        if k=="fairness_proxy":
            d=_numeric(metrics.get("disparity"));row[k]=100-d if d is not None else None
        elif k=="recovery_duration_observed":row[k]=metrics.get(k) if isinstance(metrics.get(k),bool) else None
        elif k=="recovery_observation_fraction":
            count=_numeric(metrics.get("recovery_duration_count"));censored=_numeric(metrics.get("recovery_duration_censored"))
            row[k]=count/(count+censored) if count is not None and censored is not None and count+censored>0 else None
        else:row[k]=_numeric(metrics.get(k))
    # Earlier variants may report zero wait with zero approvals. In that
    # case mean waiting time is not an observed measure and remains null.
    if row["approved_requests"]==0:
        row["mean_wait_minutes"]=None
    if row["recovery_duration_count"]==0:row["mean_recovery_minutes"]=None
    row["resource_conserved"]=metrics.get("resource_conserved") if isinstance(metrics.get("resource_conserved"),bool) else None
    return row

def _stat_value(row,key):
    value=row.get(key)
    return int(value) if key=="recovery_duration_observed" and isinstance(value,bool) else value

def run_experiment(config=None,runs=30,seed=42,strategies=None):
    """Run each selected strategy with each of the same derived seeds.
    Return JSON-ready raw trial rows, per-strategy summary and matched
    differences against centralised (or first chosen strategy).
    """
    from simulation import simulate_metrics
    runs=_integer(runs,"Runs",1,200);seed=_integer(seed,"Seed",0,2**32-1)
    base=_config(config);base["require_approval"]=False;chosen=_strategies(strategies);seeds=_seeds(seed,runs)
    rows=[]
    for strategy in chosen:
        for trial,trial_seed in enumerate(seeds,1):
            c=copy.deepcopy(base);c.update(strategy=strategy,seed=trial_seed)
            metrics=simulate_metrics(c)
            if not isinstance(metrics,dict):raise ValueError("Simulation returned invalid metrics.")
            rows.append(_row(metrics,strategy,trial_seed,trial))
    by={s:[r for r in rows if r["strategy"]==s] for s in chosen}
    summary={s:{k:interval(_stat_value(r,k) for r in by[s]) for k in METRICS} for s in chosen}
    reference="centralised" if "centralised" in chosen else chosen[0]
    paired={}
    for s in chosen:
        if s==reference:continue
        paired[s]={}
        for k in METRICS:
            differences=[_stat_value(a,k)-_stat_value(b,k) if _stat_value(a,k) is not None and _stat_value(b,k) is not None else None for a,b in zip(by[s],by[reference])]
            paired[s][k]=interval(differences)
    conserved={s:{"passed":sum(r["resource_conserved"] is True for r in by[s]),
                   "failed":sum(r["resource_conserved"] is False for r in by[s]),
                   "unknown":sum(r["resource_conserved"] is None for r in by[s])} for s in chosen}
    return {"seed":seed,"runs":runs,"seeds":seeds,"strategies":chosen,"config":base,
            "summary":summary,"rows":rows,"reference":reference,"paired_differences":paired,
            "resource_integrity":conserved,"primary_metrics":list(PRIMARY),"decision_mode":"automatic_simulation_only",
            "limitations":list(LIMITATIONS),"limitations_ar":list(LIMITATIONS_AR)}

def sensitivity(config=None,runs=20,seed=42,strategy=None):
    """Vary actual resource and uncertainty factors one at a time with matched seeds.
    The engine must explicitly support each input; no fabricated effects.
    """
    runs=_integer(runs,"Runs",1,100)
    seed=_integer(seed,"Seed",0,2**32-1)
    base=_config(config);base["require_approval"]=False;strategy=strategy or base.get("strategy","centralised")
    _strategies([strategy])
    axes=[]
    # Factors use actual engine-configured values; reject unsupported settings.
    for f,values in (("resource_scale",(.75,1,1.25)),("uncertainty",(0,1,2))):
        if f not in base:
            raise ValueError(f"Engine does not expose the sensitivity factor {f!r}.")
        baseline=base[f]
        for v in sorted(set((*values,baseline))):
            c=copy.deepcopy(base);c[f]=v
            exp=run_experiment(c,runs,seed,[strategy])
            applied=exp["config"].get(f)
            if applied!=v:
                raise ValueError(f"Engine did not retain {f!r} sensitivity input.")
            axes.append({"factor":f,"value":v,"baseline_value":baseline,"strategy":strategy,
                         "metrics":exp["summary"][strategy],"raw_rows":exp["rows"]})
    return {"seed":seed,"runs":runs,"strategy":strategy,"config":base,"rows":axes,"decision_mode":"automatic_simulation_only",
            "limitations":list(LIMITATIONS),"limitations_ar":list(LIMITATIONS_AR)}

def export_csv(experiment):
    """CSV data (string) containing trial-level outcomes, not invented summaries."""
    if not isinstance(experiment,dict) or not isinstance(experiment.get("rows"),list):
        raise ValueError("Supply an experiment result containing trial rows.")
    fields=["strategy","seed","trial",*METRICS,"resource_conserved"]
    buffer=io.StringIO(newline="")
    writer=csv.DictWriter(buffer,fieldnames=fields,extrasaction="ignore")
    writer.writeheader()
    for row in experiment["rows"]:
        if not isinstance(row,dict) or row.get("strategy") not in STRATEGIES:
            raise ValueError("Invalid trial row.")
        clean={k:row.get(k) for k in fields}
        for k,v in clean.items():
            if k!="strategy" and v is not None and not isinstance(v,(int,float,bool)):
                raise ValueError("Invalid non-numeric trial field.")
        writer.writerow(clean)
    return buffer.getvalue()

# Friendly aliases for local integration.
experiment=run_experiment
csv_export=export_csv

def _clean(value):
    import json
    if isinstance(value,(dict,list,tuple)):
        value=json.dumps(value,ensure_ascii=False,sort_keys=True)
    return str(value if value is not None else "").replace("\\","\\\\").replace("|","\\|").replace("\n"," ").replace("\r"," ").replace("<","&lt;").replace(">","&gt;")

def _fmt(value,ar=False):
    n=_numeric(value)
    return ("غير متاح" if ar else "unavailable") if n is None else f"{n:,.3f}".rstrip("0").rstrip(".")

def _interval_text(stats,ar):
    return f"{_fmt(stats.get('low'),ar)} – {_fmt(stats.get('high'),ar)}"

def _table(headers,rows):
    return ["| "+" | ".join(_clean(h) for h in headers)+" |","| "+" | ".join("---" for _ in headers)+" |",*("| "+" | ".join(_clean(x) for x in row)+" |" for row in rows)]

def report(config,experiment,sensitivity_result=None):
    """English/Arabic Markdown research report from computed trial summaries.

    Config is the exact experiment config if available. No rankings, official
    claims, recommendations for real intervention, or fabricated findings.
    """
    if not isinstance(experiment,dict) or not isinstance(experiment.get("summary"),dict):
        raise ValueError("Run an experiment before preparing a research report.")
    config=experiment.get("config") or config or {}
    summary=experiment["summary"];chosen=experiment.get("strategies",list(summary))
    ref=experiment.get("reference")
    result={}
    for ar in (False,True):
        t=lambda en,ara:ara if ar else en
        translate=lambda s:STRATEGY_LABELS.get(s,(s,s))[int(ar)]
        metric_label=lambda k:METRICS.get(k,(k,k,""))[int(ar)]
        lines=[t("# SANAD | سند — Research experiment report","# سند | SANAD — تقرير التجربة البحثية"),"",
               "> "+t("Independent fictional research prototype; not an NCSC product, official endorsement, compliance assessment or operational decision tool.",
                     "نموذج بحثي افتراضي مستقل وليس منتجاً للمركز الوطني أو اعتماداً رسمياً أو تقييماً للامتثال أو أداة قرار تشغيلي."),"",
               t("## Experimental setup","## إعداد التجربة"),"",
               f"{t('Master seed','البذرة الرئيسة')}: {_clean(experiment.get('seed'))}  ",
               f"{t('Replications per strategy','التكرارات لكل سياسة')}: {_clean(experiment.get('runs'))}  ",
               f"{t('Synthetic configuration','الإعداد الافتراضي')}: {_clean(config)}  ",
               f"{t('Exact derived seeds','البذور المشتقة')}: {_clean(experiment.get('seeds',[]))}","",
               t("Decision mode: automatic policy decisions inside the fictional simulation only; human-approval pause disabled for complete benchmarks.", "نمط القرار: قرارات السياسة تلقائية داخل النموذج الافتراضي فقط؛ عُطّل التوقف للموافقة البشرية للمقارنات الكاملة."),"",
               t("All displayed metrics and intervals are obtained from the supplied experiment. The same master seed produces the same derived seeds for every strategy.",
                 "جميع المؤشرات والفترات المعروضة من التجربة المقدمة. تولد البذرة الرئيسة نفس البذور المشتقة لكل سياسة."),"",
               t("## Observed strategy outcomes","## النتائج المرصودة للسياسات"),"",
               t("Mean and two-sided approximate Student-t 95% interval; unavailable values are not zero.",
                 "المتوسط وفترة ثقة 95% تقريبية ثنائية الطرف بطريقة ستودنت؛ القيم غير المتاحة ليست صفراً."),""]
        rows=[]
        for strategy in chosen:
            stats=summary.get(strategy,{})
            for k in METRICS:
                v=stats.get(k)
                if not isinstance(v,dict):continue
                rows.append([translate(strategy),metric_label(k),METRICS[k][2],_fmt(v.get("mean"),ar),_interval_text(v,ar),_fmt(v.get("p50"),ar),_fmt(v.get("p95"),ar),v.get("n")])
        lines+=_table([t("Strategy","السياسة"),t("Metric","المؤشر"),t("Unit","الوحدة"),t("Mean","المتوسط"),t("95% interval","فترة 95%"),"P50","P95","n"],rows)
        lines+=["",t("## Paired-seed differences","## الفروق بالبذور المقترنة"),"",
                f"{t('Reference','المرجع')}: {_clean(translate(ref)) if ref else t('not supplied','غير مقدم')}",
                "",t("Differences are variant minus reference for equal trial seeds. Positive values do not necessarily indicate improvement.",
                     "الفروق هي البديل ناقص المرجع للبذور المتطابقة. القيم الموجبة لا تعني تحسناً بالضرورة."),""]
        paired=experiment.get("paired_differences") or {}
        delta_rows=[]
        for strategy,stats in paired.items():
            for k in PRIMARY:
                v=stats.get(k)
                if isinstance(v,dict):delta_rows.append([translate(strategy),metric_label(k),_fmt(v.get("mean"),ar),_interval_text(v,ar),v.get("n")])
        if delta_rows:
            lines+=_table([t("Strategy","السياسة"),t("Metric","المؤشر"),t("Mean paired difference","متوسط الفرق المقترن"),t("95% interval","فترة 95%"),"n"],delta_rows)
        else:lines+=[t("No comparator selected.","لم يُحدد بديل للمقارنة.")]
        lines+=["",t("## Resource conservation checks","## اختبارات حفظ الموارد"),""]
        integrity=experiment.get("resource_integrity") or {}
        lines+=_table([t("Strategy","السياسة"),t("Passed","ناجح"),t("Failed","فاشل"),t("Unknown","غير معروف")],[(translate(s),r.get("passed"),r.get("failed"),r.get("unknown")) for s,r in integrity.items()])
        lines+=["",t("## Sensitivity experiment","## تجربة الحساسية"),""]
        if sensitivity_result and isinstance(sensitivity_result.get("rows"),list):
            axislabels={"resource_scale":t("Resource scale","مقياس الموارد"),"uncertainty":t("Uncertainty","عدم اليقين")}
            sensitivity_rows=[]
            for r in sensitivity_result["rows"]:
                mm=r.get("metrics") or {}
                for k in PRIMARY:
                    v=mm.get(k)
                    if isinstance(v,dict):sensitivity_rows.append([axislabels.get(r.get("factor"),r.get("factor")),r.get("value"),r.get("baseline_value"),metric_label(k),_fmt(v.get("mean"),ar),_interval_text(v,ar),v.get("n")])
            lines+=_table([t("Factor","العامل"),t("Value","القيمة"),t("Baseline","المرجع"),t("Metric","المؤشر"),t("Mean","المتوسط"),t("95% interval","فترة 95%"),"n"],sensitivity_rows)
            lines+=["",t("Only one factor was changed per condition using matched seeds; differences depend on this fictional model.",
                        "تغير عامل واحد لكل حالة باستخدام بذور متطابقة؛ الفروق تعتمد على هذا النموذج الافتراضي.")]
        else:lines+=[t("No sensitivity experiment supplied; no sensitivity effect is claimed.","لم تُقدم تجربة حساسية ولا يُدعى أثر للحساسية.")]
        lines+=["",t("## Interpretation and human review","## التفسير والمراجعة البشرية"),"",
                t("Inspect the trade-offs across availability, recovery, disparity, transfer workload, unmet demand and decision delay. No single winning policy is inferred; changing outcomes alone does not prove a real-world causal effect.",
                  "راجع المفاضلات بين التوفر والتعافي والتفاوت وعبء النقل والطلب غير المستوفى وتأخير القرار. لا تُستنتج سياسة فائزة؛ لا يثبت تغير النتائج أثراً سببياً حقيقياً."),
                t("Keep the exact configuration, raw CSV rows and seeds for reproduction. Any proposed policy requires an authorised human review; the software cannot approve or execute real transfers.",
                  "احتفظ بالإعداد والصفوف الخام بصيغة CSV والبذور لإعادة الإنتاج. تتطلب أي سياسة مراجعة بشرية مخولة ولا يوافق البرنامج على نقل فعلي أو ينفذه."),"",
                t("## Research limitations","## حدود البحث"),""]
        lines+=["- "+x for x in (LIMITATIONS_AR if ar else LIMITATIONS)]
        result["ar" if ar else "en"]="\n".join(lines)+"\n"
    return result

generate_report=report
