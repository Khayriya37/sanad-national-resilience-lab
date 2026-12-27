# SANAD research methodology and experiment protocol

**Independent fictional cyber-resilience simulation.** This is a documented research plan; simulations and software tests only establish behavior in the model. They do not validate real national service capacity, dependencies, cyber preparedness or government processes.

## 1. Unit of analysis and model

SANAD represents abstract service organizations in eight fictional sectors: government, healthcare, transportation, financial_services, telecommunications, energy_utilities, manufacturing and emergency_support. The sector labels are generic; they do not identify existing institutions, critical infrastructure or actual dependencies. Agents represent simulated decision-making and support allocation, not physical robots or autonomous actors with system permissions.

The model compares five strategy IDs: **centralised**, **decentralised**, **hybrid**, **independent**, and **cooperative**. Their detailed tie-breaking and assumptions must be taken from the engine/tests. Centralised: all-sector assistance, priority ordering, two-step base automatic-approval delay and at most three approvals per step. Decentralised: same-sector support only, one-step base delay. Hybrid: same-sector support first, then cross-sector, one- or two-step base delay and up to five approvals per step. Independent: no transfers. Cooperative: cross-sector donor-surplus and priority-aware support, zero-step base delay and up to eight approvals per step. Synthetic communication disruptions may increase delay. With require_approval true, requests remain pending until a simulation-only approve/reject/partial/reallocate decision; with it false, the model uses its automatic hypothetical rules. These are fictional model policy rules, not an endorsement of delegated actual authority. Because policy variants differ in both transfer scope and modeled timing/capacity, comparisons estimate effects of the entire policy bundle, not isolated coordination topology. Test specific components separately where possible. In a future real decision all proposed allocations would remain subject to lawful authorization and human review; a simulated approval event has no real authority. No automatic operation on real systems.

The replication is one complete simulated run, starting with the same synthetic initial state as the policy alternatives. Per-step and per-organization observations within that run are correlated; they are not independent samples for significance testing.

## 2. Inputs and reproducibility

Each run records, at minimum:

| Configuration field | Interpretation |
|---|---|
| name | Fictional experiment label |
| seed | Random-seed identifier; save as part of configuration |
| strategy | One of the five declared coordination alternatives |
| scenario | balanced, service_disruption, supply_shortage, resource_limit, staff_shortage, communications, third_party, natural_disaster, combined |
| steps | Simulated horizon in discrete steps (maximum 180) |
| interval_minutes | Model-time spacing, not actual incident timing |
| organisations_per_sector | Number of abstract organizations in the fixture |
| require_approval | Simulated approval-rule setting; not authorization to act on real services |
| severity | Configurable synthetic disruption intensity (1–5; default 3); not a real threat assessment |
| resource_scale | Changes available generated support/reserve as implemented; 1.0 is the scenario reference |
| uncertainty | Perturbs disruption and staffing assumptions as implemented; 1.0 is reference |
| organisations | Optional synthetic per-organization overrides; use only fictional IDs and declared values |

Save the repository commit or source SHA-256, engine version, runtime version, OS, run configuration, seed list, outputs and analysis procedure. Run a same-config/same-seed replay to check deterministic reproducibility. Reproducibility is necessary but not sufficient for model validity.

Resources are **durable abstract support units**, not real personnel/equipment. Transfers move units between fictional inventories and must conserve the aggregate modeled supply. Throughput uses declared modeled service capacity rather than literal staff hours.

### Fair comparison

1. Construct one synthetic scenario configuration and freeze all controllable inputs except strategy. All policy alternatives use equal initial resource budgets, capacities, organizations, severity, horizon, interval, approval assumption and uncertainty. Where policy-specific rules intentionally differ (information visibility, transfer opportunities, coordination costs), describe those as part of the intervention. A policy receiving extra information or resources is not a pure coordination-only comparison.
2. Choose seed sets before examining comparative outcomes. Example: seeds 1001–1100 (100 replications per policy/scenario), subject to runtime and pilot precision. Keep an independent prespecified pilot seed set (e.g., 901–920) to check bugs/variance without choosing results.
3. Use the same seeds across policy alternatives. Identical seed values yield paired initial randomness, but if variants consume random draws in different orders, the draws might not remain matched throughout. Check the actual RNG design; equal seeds alone do not prove common random numbers. Ideally use independent keyed exogenous streams where the implementation supports them.
4. Do not automatically exclude adverse results or unfinished recoveries. Report horizon censoring and all failures; if a run is invalid, log the reason and rerun using a predefined rule.
5. Keep scenario strata separate, then aggregate with declared weighting if needed. A balanced-scenario result should not conceal adversely affected services in a combined disruption. Multiple comparisons require cautious inference or a preselected primary contrast.

The repository's automated tests and UI can support exploratory checks. Formal replication counts, intervals and sensitivity claims must be based on actual executed experiments and exported output, not a promise that the complete protocol has run.

## 3. Core metrics and interpretation

The following names correspond to current engine result concepts. Confirm precise definitions, treatment of zero denominators, numeric bounds, units and aggregation order in the engine source and tests before analysis; do not substitute these descriptions for implementation.

| Key | Measure / units | Interpretation and caveat |
|---|---|---|
| resilience | Capacity-weighted current service availability (%) | Model-derived index; greater weight on higher-capacity fictional entities. NOT a validated national resilience score. |
| availability | Mean current availability over organizations (%) | Alternative equal-organization view; contrast with capacity-weighted index. |
| recovery_rate | 100 × cumulative resolved disruption workload / cumulative generated disruption units | Workload clearance proxy, distinct from service health and elapsed restoration time. |
| avg_service_loss | Mean over observed steps of 100 minus capacity-weighted availability (percentage points) | Horizon-dependent service-loss proxy; for same fixed step duration compare policies; not a monetary cost. |
| unmet_demand / total_backlog | Current abstract remaining work units | Captures unfinished tasks; lower does not by itself prove fairness or response quality. |
| resource_total / resource_conserved | Total support units / conservation check | Confirm equal starting supply and invariant through transfers. A false invariant invalidates the run. |
| transfers / transferred_units / requests | Counts and abstract units | Coordination activity, not measured overhead cost or effectiveness by itself. |
| approved / rejected / pending | Simulated request statuses | Approval rule behavior, not real approval or permission. Distinguish pending from denied and completed requests. |
| mean_wait_minutes | Mean modeled wait for approved requests (minutes) | Does not describe pending or rejected requests; inspect unresolved share and worst waits separately. |
| affected / recovered (organization counts as emitted) | Count of synthetic organizations | Respect the engine threshold/definition; do not infer actual operators or citizens affected. |
| disparity | Max minus min organization availability (percentage points) | Extreme-gap indicator; can be zero when all services perform poorly. Pair with mean/min and sector-level outcomes. |
| coordination_efficiency | Resolved request share (%) | Check exact definition of resolved status; not a standard national performance score and not always an indicator of equitable support. |
| resource_utilisation | Realized work relative to modeled available recovery throughput (%) | High utilization may signal useful effort or capacity strain; report unmet demand alongside it. |

For elapsed trajectories, plot the series over the same horizon. If exporting per-step availability, compare area-under-loss-curve or mean loss with the specified time step and weighting; don't treat a horizon-limited recovery as complete. Use one primary metric pre-specified (e.g., average service loss), with availability and fairness as safety/interpretation outcomes. Distinguish cumulative from final-state metrics.

### Fairness and trade-offs

- Report both capacity-weighted resilience and unweighted organization availability; neither weighting is inherently equitable.
- Compare per-sector/member trajectories, minimum availability, maximum–minimum disparity and remaining workload. Where no per-sector summary is provided, calculate it from actual emitted rows rather than inventing values.
- Report unresolved/rejected/pending request proportions and waits by sector if traces support that analysis. Mean wait for approved requests alone can hide exclusion or indefinite queues.
- A low disparity can arise when every service performs poorly. A high mean can mask a badly affected minority. A policy with more transfers may consume coordination effort, but transfers alone are not cost.
- If introducing a fairness constraint or prioritizing certain services, declare a rationale and test multiple plausible fictional weights. Do not assign a normative value to real sectors, groups or citizens. Add optional alternative indices only if defined and calculated transparently from actual scenario output.
- Compare policies on multiple dimensions or a Pareto plot instead of declaring a universally 'best' strategy. Normative priority decisions require authorized human review.

## 4. Uncertainty and replication analysis

For metric m and policy p, let Y(i,p,m) denote one run-level observation with seed i. For each baseline–variant comparison use D(i,m)=Y(i,variant,m)−Y(i,baseline,m) for matched seeds and fixed scenario. Report the mean, median, interquartile range and 95th/5th percentiles as appropriate to the direction of the metric; compute sample size from completed valid paired replications.

A prespecified approximate paired mean 95% interval is mean(D) ± t(0.975,n−1) × s(D)/sqrt(n) if differences and replication assumptions justify that procedure. Alternatively report a reproducible nonparametric bootstrap of **paired complete runs** (resample seed pairs, not individual time points; record bootstrap seed and resample count), or a suitable robust interval. A confidence interval is conditional on the simulated model and sampling design, not external validation or a prediction interval for a real government. For small or degenerate samples, show individual observations/quantiles and acknowledge uncertainty. Do not call a difference significant because two unpaired marginal intervals fail to overlap; avoid unsupported causal or statistical claims.

The experiment design can start at 100 replications per scenario/policy and increase after a separately reported pilot if precision is insufficient. For runtime-limited demonstrations, fewer runs are illustrative rather than confirmatory. Investigate tails and failure frequency, especially in severe or combined scenarios. Record chosen stopping rule before selecting outcomes. Where useful report effect sizes with units (percentage points or abstract work units), not just a p-value.

## 5. Sensitivity plan

Use the documented configuration bounds; proposed grid values below must be validated against current engine input constraints. Keep one common seed set for all paired comparisons and save settings. Change one factor at a time initially, then a pre-specified factorial subset for interactions. No real service values are recommended.

| Synthetic factor | Baseline | Variants to check | Research question |
|---|---|---|---|
| Scenario | balanced | service_disruption, supply_shortage, resource_limit, staff_shortage, communications, third_party, natural_disaster, combined | Does a relative advantage depend on disruption context? |
| Resources | resource_scale 1.0 | 0.75, 1.25 (if within allowed bounds) | Does support scarcity change the effect of coordination? |
| Uncertainty | uncertainty 1.0 | 0.5, 1.5 (if permitted) | Does relative performance persist under synthetic variability? |
| Approval | declared baseline | switch require_approval in otherwise identical experiment | How does model waiting or message status affect outcomes? |
| Severity | fixture default | documented allowed low/high values | Does relative performance change with disruption intensity? |
| Horizon/step size | fixed baseline | separate convergence/stability checks | Are results horizon- or discretization-dependent? Do not pool different horizons unquestioningly. |
| Dependency/capacity | fixed fictional fixture | deliberately changed synthetic overrides only | Are conclusions driven by graph assumptions or weights? |

One-factor-at-a-time sensitivity does not estimate global sensitivity or interactions. For stronger claims specify an authorized, reproducible factorial/Latin hypercube or other appropriate design, distributions, sample size and analysis. If actual engine supports only selected sweeps, label further analysis as proposed and export configurations/results for external review. Investigate robustness of rankings under alternative capacity weights and fairness definitions.

## 6. Verification and acceptance criteria

- Smoke test every scenario and policy with a bounded synthetic configuration.
- Same-version/config/seed must reproduce results. Confirm different seeds can vary outcomes when stochastic terms enabled.
- Check finite/bounded availability, nonnegative resource/working inventories and backlog, no illegal self-transfer or unsupported entity dependency, approval constraints, and resource conservation. Test empty/unavailable resource, communication constraint and extreme authorized parameter boundaries as the engine supports them.
- Confirm horizon length/time order and that summary fields match independently computed values from saved rows. Verify requested export format and run metadata.
- Compare policies with identical fictional graphs, budgets and scenario seeds; log any difference deliberately introduced.
- Test fairness metric edge cases, including equal availability, uneven availability, and all services equally low. Report actual completed tests and unresolved failures, not checklist completion by assertion.
- For future face-validation seek independent expert review of model behavior and assumptions with synthetic examples only. No data collection from real entities without appropriate authorization and review.

## 7. Limitations and data ethics

The model is an abstract computational experiment, not a digital replica of Bahrain or any other island state. Organization labels, resource units, service dependencies, values and policies are fictional. Resource movement, availability, approvals, messages and restoration happen only in software. The model does not implement cybersecurity detection, attacks, recovery operations, physical systems, legal authority, real notification or validated operational readiness.

Model structure, random distributions, parameter reliability, discrete time, dependency representation, weighting and resource assumptions can materially influence output. Assumptions and fairness definitions are contestable. Findings may not generalize even to another fictional graph, much less a real state. No validated external benchmarks or actual government data are part of the prototype. Use human oversight, explainability, independent research review, appropriate approvals, and avoid operational recommendations from synthetic output alone.

No results are included here. Obtain numerical observations by executing the exact saved configuration with actual code; do not fabricate improvements, variance, confidence bounds or national impact. See [PAPER_OUTLINE.md](PAPER_OUTLINE.md), [ALIGNMENT.md](ALIGNMENT.md) and [DEMO.md](DEMO.md).
