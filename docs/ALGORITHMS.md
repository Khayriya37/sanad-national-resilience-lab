# SANAD abstract resilience model — version 1.0

## Scope

SANAD is an independent fictional national resilience research exercise. The
eight sector labels are general concepts (government, healthcare,
transportation, financial services, telecommunications, energy/utilities,
manufacturing, emergency support). Every organisation is a synthetic numbered
fictional unit. No real service map, dependencies, locations, capacities,
organisational structures, government procedure, infrastructure access,
operational data or robotics is modelled. Generic disruption events represent
hypothetical work to be recovered, not technical attacks or vulnerabilities.

## Entity and time model

A seeded semantic RNG generates 1–8 units in each sector (8–64 total).
Nominal staff = 10–30 units, capacity = 3×staff plus 0–15 abstract work units,
demand = rounded 72–96% of nominal capacity. Initial durable support resources
are rounded staff × Uniform(.42,1.8) × resource_scale, at least one; protected
reserve is rounded 45% of those resources, at least one. These are invented
assumptions, not public or confidential estimates. Staff/capacity/resource/
reserve/demand/priority can be overridden in an explicit per-organisation
configuration. Resources and reserve are integer units. Priorities 1–5 are
illustrative exercise preferences, not actual sector risk rankings.

The model advances in deterministic discrete time steps (default 24 intervals
of 15 simulated minutes; horizon 1–180 steps, interval 1–120 min).
A precomputed exogenous workload schedule is generated independently of
coordination strategy, using SHA-256 semantic input seeds and Python Random.
Waves span the configured observation horizon including its last tick, so the
final snapshot may include unresolved fresh workload. For each wave, 13% of
units (minimum two, bounded by total) or 30% for combined disruptions receive
a generic event. The identities are fictional; events are selected
independently of coordination policy. There is no physical propagation model. Each unit has one seeded abstract
cross-sector support relationship from another fictional unit. These random
links are neither real sector dependencies nor an actual service topology.
A third-party event temporarily marks that incoming relationship unavailable
for a bounded number of intervals, excluding it from automatic matching and
both simulated automatic and human transfers. Other eligible donors remain
available pursuant to the policy. At its expiry, the link becomes available
again and an event records the restoration.
Support resource scaling changes initial inventory/reserve, not the
scheduled event identities/times. Uncertainty scales bounded ±30% relative
variation by the user-specified factor (0–2; default 1).

## Generic scenario definitions

- balanced: mixed generic events.
- service_disruption: additional abstract recovery work.
- supply_shortage or resource_limit: temporary local support accessibility.
- staff_shortage: temporary staff availability constraint.
- communications: temporary coordination delay.
- third_party: generic third-party support constraint and coordination delay.
- natural_disaster: generic multi-constraint exercise with no locations.
- combined: mixed generic events with higher fictional event concurrency.

An event adds rounded capacity × (.30 + .22×severity) × scenario factor ×
bounded variation recovery work units, at least one. Severity is 1–5.
Factors are 1 service, .8 support/resource, .75 staff, .6 communications,
.9 third party, 1.3 generic natural disaster. Applicable fictional staff
availability is capped at max(30%, 100%−(8+6×severity)×variation);
applicable support accessibility similarly max(30%, 100%−(9+6×severity)×variation).
Coordination delay is bounded to five extra intervals. At the end of a step,
staff availability improves by six percentage points, support accessibility
by eight percentage points, and coordination delay decreases by one interval.
These are hypothetical recovery rates for experimentation, not measured facts.

## Recovery and assistance

A step applies scheduled disruptions, determines assistance needs, resolves
due hypothetical policy requests, processes work and updates availability.
Per-unit potential recovery throughput (work units per step) is:

    min(1.8 × staff × staff_availability/100,
        1.5 × support_resource × resource_access/100,
        .5 × nominal_capacity)

Actual processed work is min(backlog, integer floor of potential throughput).
Backlog = cumulative generated recovery work − cumulative processed work.
Resources are durable support units; processing work does not consume them.
Staff and other assets are not physically moved.

A recipient with backlog > max(3,1.5×local throughput) and insufficient
support for its target (min(staff throughput, half nominal capacity,
backlog/2)) may request up to 12 units. Potential donor surplus =
max(0, inventory − max(protected reserve, required support for donor's
own four-step workload horizon)). Existing pending promised amounts are
deducted while creating requests; a donor's safe surplus is re-evaluated
at approval, with partial simulated allocations or refusal when necessary.
No donor can lose resources below its reserve. Every transfer subtracts from
one inventory and adds exactly the same integer amount to another.
Resource and workload conservation are checked after every step and decision.

## Strategy rules

| Policy | Donor eligibility and selection | Hypothetical base wait | Allocation cap per step |
|---|---|---:|---:|
| Centralised | All sectors, largest safe surplus; requests ranked priority then age | 2 intervals | 3 |
| Decentralised | Same-sector only, donor with lower backlog then surplus; FIFO | 1 interval | Number of fictional units |
| Hybrid | Prefer same-sector, else cross-sector; donor surplus, priority-ranked | 1 same-sector, 2 cross-sector | 5 |
| Independent | No automatic assistance matching or transfer | None | 0 |
| Cooperative | All sectors, recipients ranked priority then lower availability; donor safe surplus with lower-priority tie-break | 0 intervals | 8 |

A generic coordination constraint adds up to five intervals to the automatic
hypothetical wait. The strategies are declared assumptions; none is presumed
superior. A zero-request strategy has no observed coordination efficiency.

If require_approval is true, requests remain pending for explicit exercise
user decision; run() pauses on pending requests. step() can explicitly
advance one interval even with unresolved requests (local processing continues).
Approve, partially approve or reject; reject transfers nothing; approved
amount must fit current safe donor surplus and the original request. Manual
reallocation protects the donor reserve and conserves inventory; manual
priority editing affects subsequent allocations. Decisions and transfers
are auditable. No real approval or external action occurs. Automatic resolution
when manual review is off is a *simulation policy assumption only*.

## Indicators

| Key | Definition / units |
|---|---|
| availability | Unweighted mean current unit availability, percent |
| resilience | Capacity-weighted current unit availability, percent; illustrative proxy |
| recovery_rate | 100×cumulative cleared / cumulative generated recovery work (100 before any disruption), percent |
| avg_service_loss | Mean end-of-step (100−capacity-weighted availability) over observed intervals, percent |
| unmet_demand, total_backlog | Remaining abstract recovery workload, work units |
| service_shortfall | Current sum normal demand minus delivered service, abstract units |
| resource_total | Sum durable support inventories, integer units |
| resource_conserved | Boolean equality with initial total |
| transfers / transferred_units | Count of transfer records / cumulative moved units, not unique inventory |
| requests, approved_requests, rejected_requests, pending_requests | Counts |
| mean_wait_minutes | Mean time requested to resolved among approved requests, minutes; 0 if unobserved |
| affected_organisations / recovered_organisations | Count ever affected / affected and zero backlog with ≥99.99% current availability |
| disparity | Maximum minus minimum unit availability, percentage points |
| coordination_efficiency | 100×resolved/requested requests, percent; 0 with no requests, use coordination_observed flag |
| resource_utilisation | 100×cumulative processed work / cumulative modelled potential recovery throughput, percent |
| generated_work / recovered_work | Cumulative modelled workload generated/processed, work units |
| mean_recovery_minutes | Mean observed first-episode restoration duration, simulated minutes; null if none |
| recovery_duration_count / recovery_duration_censored | Ever affected units whose initial episode has fully restored / has not yet fully restored |
| recovery_duration_observed | True when at least one first recovery duration is observed |
| relationships_unavailable | Count of currently unavailable fictional support relationships |

Unit availability = clamp to [0,100] of 100 ×
(1 − min(.95, backlog / (2.5 × nominal_capacity))) ×
(.4 + .6 × staff_availability/100). Delivered service is min(demand,
nominal_capacity × availability/100). Availability and resilience are
illustrative scenario indices; no validated national SLA or causal conclusion.
Cumulative statistics aggregate simulated workload and staff throughput only.
Recovery duration measures elapsed interval minutes from the beginning of the
first affected tick to the end of the first tick with zero backlog and
availability ≥99.99%. The discrete interval formula is
(first_recovered_tick − first_affected_tick + 1) × interval_minutes.
A unit later affected again retains the first observed duration, so the
current recovered count and observed first-episode count can differ.
Unrestored first episodes are right-censored at the observation horizon and
excluded from the reported mean. The observed count and censored count must
accompany any comparison: a lower observed mean with many censored cases
is not evidence of better restoration. This is conditional observed-case
timing, not a survival or complete-population recovery estimate.
Resource utilisation includes potential recovery throughput from idle units,
not employment productivity, hardware or physical asset utilisation.

## Stable API and replay

- default_config(), validate(config)
- Simulation(config), Simulation.from_state(saved_snapshot): local state object.
- snapshot() returns a deep JSON-safe copy. step() advances one interval;
  run(steps=None) advances to horizon or pending human decision; pause() marks
  paused without wall-clock execution.
- decide(id,"approve"|"partial"|"reject",amount=None), reallocate(from,to,amount),
  set_priority(org_id,priority): explicit hypothetical user decisions.
- replay(tick): read-only reconstruction of recorded state. History includes
  bounded per-tick snapshots of organisations, metrics, events and transfers,
  and tracks latest same-tick human revisions. Full cumulative request states
  are reconstructed from request/resolution ticks. Replay never changes the
  live state and is not a branching/undo engine.
- simulate(config) returns snapshot, simulate_metrics(config) returns identical
  metrics without retaining replay snapshots, for efficient research repeats.
- compare(config,strategies=None) uses identical seed and exogenous events.
  If approval is enabled, outcomes may pause before horizon and should not
  be compared as completed runs.

## Research limitations and testing

Use same seeds, workload assumptions, horizon and resource baselines across
strategies. Sensitivity sweeps may vary resource_scale and uncertainty;
their results are conditional on these artificial rules. No probabilities or
durations are fitted to observed real incidents. Compare across multiple seeds
and disclose pending decisions or incomplete horizons. The independent
strategies do not estimate real vulnerabilities or service performance.
Hypothetical human choices can demonstrate approval workflows but do not
constitute evidence about government approval structures.

Run: python -B -m unittest discover -s tests -p test_simulation.py -v

Eleven automated tests cover deterministic seed reproduction, common disruption
schedule across five policies, synthetic data validation, every-step resource
and workload conservation, manual approval/rejection/partial allocation,
priority and reallocation, resume/replay, sensitivity axes, all scenarios and
maximum horizon with finite JSON (null for unobserved recovery duration), first observed recovery timing and fictional support relationship constraints. No network or actual data used.
