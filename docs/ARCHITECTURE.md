# Architecture and local API

The browser renders actual simulation snapshots and sends bounded JSON requests to a local-only Python HTTP server. The state engine generates fictional organisations and events from a seed; resource accounting and human decisions are deterministic. The research module runs independent seeded trials, calculates sample statistics, exports CSV and creates bilingual reports. No actual networks or real geographic data. All state is process memory; JSON/CSV/Markdown export are browser downloads. Starting a new exercise replaces state.

~~~mermaid
flowchart LR
  B[English Arabic browser] -->|local JSON| H[127.0.0.1 HTTP API]
  H --> S[Simulation state engine]
  S --> O[Fictional organisations]
  S --> L[History and replay]
  H --> R[Research experiments]
  R --> S
  R --> X[CSV JSON bilingual reports]
~~~

| Method | Endpoint | Input/result |
|---|---|---|
| GET | /api/health | Local status / isolated test flag |
| GET | /api/bootstrap | Default seeded configuration |
| GET | /api/state | Complete exercise snapshot |
| POST | /api/new | config |
| POST | /api/step | {} |
| POST | /api/pause | {} |
| POST | /api/replay | tick; read-only historical snapshot |
| POST | /api/decision | request_id, decision approve/reject/partial, optional amount |
| POST | /api/reallocate | from_id, to_id, amount (protected reserve; conserved units) |
| POST | /api/priority | org_id, priority 1–5 |
| POST | /api/experiment | config, runs 2–30; actual results, raw CSV, EN/AR report |
| POST | /api/sensitivity | config, runs 2–12; fixed-seed one-factor analysis |

No network-facing port, external libraries or third-party scripts. Origin and media-type checks reject cross-site JSON requests; all DOM output uses textContent or SVG text nodes. No authentication, confidentiality guarantee, encrypted storage or production hardening; this is an isolated fictional research lab only. There is no database; JSON state is explicit and portable. The application must never be connected to actual government operational systems.
