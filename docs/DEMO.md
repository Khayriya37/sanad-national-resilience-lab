# SANAD | سند — Five-minute independent research demonstration

**Audience:** academic researchers and authorized stakeholders interested in national cyber resilience.
**Purpose:** explain a transparent, synthetic policy experiment.
**Status:** proposed presentation script; run the application and inspect outputs first. No numerical outcome has been anticipated or invented.

## Scenario card — "Island Service Continuity"

A wholly fictional island environment relies on abstract service organizations in eight broad sectors. A synthetic interruption creates concurrent demands for response support and reduces modeled service availability. Some fictional organizations have more support units than others; communication and approval constraints may affect how units can be shared. The model asks whether coordination strategy changes the recovery trajectory without changing the starting supply.

There is **no real incident**, actual sector capacity, operational map, known target or government procedure. Do not use real agency names, internal links, facility details, response times or intelligence. No simulated agent has real authority. This scenario is not the Bahrain National Cyber Drill or a replica of an official exercise.

## Pre-flight checklist (before anyone arrives)

1. Launch SANAD locally using the repository README; run the dependency-free/local fallback if required. Check that the application runs without internet or external systems and that no private information appears.
2. Confirm the synthetic default fixture and strategy controls. Use scenario **combined** (or balanced if combined is not suitable for the visual demonstration), fixed seed **42**, identical resource_scale **1.0** and uncertainty **1.0**. Keep severity (default 3), steps, interval length, organizations per sector and approval setting constant. Use require_approval=false for the automatic hypothetical comparison; this is simulated approval only. Optionally run a separate require_approval=true scenario to demonstrate a fictional human decision queue, never mixed into the policy-only comparison. Record the actual accepted values; if defaults are adjusted, disclose.
3. Pre-run **independent** and **cooperative** with the same seed and config except strategy, then use compare across **centralised**, **decentralised** and **hybrid** as available. Use the exact visible labels from the current build. Do not promise that one strategy wins.
4. Confirm metric definitions in engine/docs; inspect resource conservation check. Capture only generated synthetic outputs/screenshots, not actual staff or data. Keep results saved locally for a reproducible replay. If a required operation fails, say which feature failed and use only verified saved outputs.
5. For a concise public presentation, avoid formal statistical claims from one run. An optional repeated-seed comparison should report actual sample size, seed set and variability, not fabricated charts. Full protocol is in [RESEARCH.md](RESEARCH.md).

## 0:00–0:45 — Context and disclaimer

**Say:** "SANAD is a research lab for examining coordination among interdependent fictional services. It is an independent prototype, not affiliated with or approved by NCSC. Bahrain's public strategy emphasizes resilience, crisis preparation and cross-sector collaboration, so I am exploring a synthetic way to compare policy alternatives. All information here is made up; the agents do not interact with government networks."

Show the application's overview/fictional sector diagram. Cite the official 2025–2028 summary using [ALIGNMENT.md](ALIGNMENT.md). Do not show or imitate a real national topology.

## 0:45–1:30 — Define the controlled experiment

Show the synthetic scenario settings and seed. Explain that each organization tracks abstract availability and support demand; available support units are finite and transfers constrained. Independent forbids transfers; decentralized allows same-sector help; centralised allows cross-sector help with stronger modeled approval limits; hybrid prefers same-sector then cross-sector; cooperative considers cross-sector donor surplus and priority. Delays and approval capacities also differ, so this compares policy bundles.

**Say:** "I hold seed, initial fixture, total support units, disruption severity, modeled time horizon, staffing/uncertainty assumption and approval setting fixed. The single intended policy change is how agents coordinate. These are assumptions, not actual Bahrain values."

Record settings and starting resource total if shown. Explain that policy differences can also imply different information scope or coordination costs, which must be interpreted as part of the tested policy.

## 1:30–2:30 — Compare independent and cooperative runs

Run the first strategy, stop or inspect its chart/trace; run cooperative with the same parameters. Show the immediate service-health trajectory and modeled resource transfers or requests. Highlight approval/wait status only if the trace includes it.

**Say:** "These outputs show how the particular software rules behave under the stated fictional conditions. The resource conservation indicator checks that transfers did not magically create resources. We can inspect the event trace to understand, not simply accept, the aggregate."

Point to actual measured values on screen without fallback invented numbers. If an invariant fails, stop the demonstration and show the diagnostic honestly. A policy can perform similarly or worse; this is scientifically useful. No actual response or permissions change.

## 2:30–3:25 — Multi-strategy view and fairness

Where implemented, compare all five strategies under the matched seed. Identify average service loss and current resilience/availability; inspect the organization disparity or minimum availability and pending/unmet demand.

**Say:** "A higher aggregate can conceal struggling services, and a small disparity can hide a uniformly bad outcome. I compare recovery, fairness, resource consumption and coordination burden rather than declaring a universally best policy. Any real priorities would require authorized human decision-making."

Use real generated chart/metric values only. If results are equal, this is an outcome, not a problem to conceal.

## 3:25–4:15 — What-if test

Change a single documented synthetic factor (e.g., lower resource_scale while maintaining fixed seed and other conditions) or run a supported sensitivity sweep. Compare directly with the same previous strategy configuration. Describe it as a stress test, not actual capacity or a real-world estimate.

If repeated-run experiments are available, identify replication count and actual uncertainty summary. If not, explain the proposed matched-seed protocol and why more than one replication is necessary. Save/export the generated configuration and results if available; don't claim any untested feature works.

## 4:15–5:00 — Evidence and next steps

**Say:** "The outcome is a reproducible research artifact, not a prediction, recommendation, readiness audit or national score. The next steps are verification, parameter sensitivity, independent domain-expert review with fictional examples, and eventual calibration only with authorized data and appropriate governance. No official affiliation, procurement or operational use is implied."

Show the public source alignment and proposed academic paper outline, titled **Evaluating Multi-Agent Coordination for National Cyber Resilience in Small Island States**. Explain that the title uses a descriptive geographic setting, not an assertion of formal UN SIDS classification. Finish by inviting a methodological question: which declared assumption should be tested next?

## Backup slide — what to report from the live run

| Item | Record actual result |
|---|---|
| Software version, scenario, exact seed, horizon, severity, uncertainty and resource scale | Generated configuration |
| Compared policy names and initial resource total | Actual run metadata |
| Current resilience and availability; mean service loss and recovery ratio | Actual values and units |
| Remaining workload and status; number or abstract units transferred | Actual values |
| Organization disparity and worst availability | Actual values; include threshold/interpretation |
| Resource conservation and test status | Actual check |
| Replications and interval method, if any | Actual executed analysis; otherwise "one illustrative run" |
| Major limitation | State at least one input/structural assumption and no real validation |

No custom numeric results are written into slides before execution. The demonstration is suitable for academic discussion only.
