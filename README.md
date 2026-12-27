# SANAD | سند — National Resilience Laboratory

A fictional island-economy research simulation for organisational cooperation during synthetic digital continuity disruptions. Intended as an independent academic demonstration, **not** an NCSC product, governmental assessment, real infrastructure model, or operational decision system.

## What works
- Interactive fictional map of eight service sectors with computed health, actual simulated resource transfers, event timeline, organisation inspector, and human approval/rejection/partial transfer, reprioritisation and manual allocation.
- Nine configurable continuity scenarios, five adaptive rules-based coordination strategies, seeded reproducibility, resources conserved across simulated organisations.
- Step, play, pause, restart and historical replay, JSON exercise export.
- Matched-seed comparative experiments, Student-t 95% confidence intervals, sensitivity trials, raw CSV and bilingual Markdown reports. No neural model or fabricated results.
- English and Arabic RTL interface; local-only server with no external dependencies or telemetry.

## Run locally
Requires Python 3.12 or compatible Python 3.10+ and a current browser. No pip packages, API key, paid service, internet or GPU. Run LaunchSanad.cmd on Windows, or python -B server.py on any supported platform. Open http://127.0.0.1:8782/. Keep the local console running. Start with 8 organisations, combined disruption, 24 steps, seed 42. Set manual approval for interactive exercise; the research tab uses automatic **simulated** decisions to compare the five policy designs. The independent strategy does not cooperate. A new exercise replaces in-memory state; export JSON first if you need it. Reports and experiment results are computed locally. No file upload or real records.

## Tests
Run python -B -m unittest discover -s tests -v, and node --check web/app.js (optional Node syntax check). The HTTP server binds only 127.0.0.1, accepts the exact local Host/Origin, limits request sizes and serves only explicit bundled static files. The research app has no authentication or production-grade isolation; anyone with local access to the service can interact with the synthetic state. Do not put sensitive information into it.

## Architecture
Browser (plain JavaScript, SVG, CSS; no external resources) → loopback JSON HTTP API (Python stdlib, lock around exercise state mutations) → seeded discrete-step simulation and resource accounting → research aggregation, paired Monte Carlo comparisons and bilingual reports. History is bounded by configuration and stored in memory. No network communication with actual organisations. The engine is independent of the interface and can be imported for reproducible CLI studies. Python and vanilla web technologies were selected because they are already installed and fully offline; React/FastAPI/Mesa are not required.

See [architecture/API](docs/ARCHITECTURE.md), [algorithms](docs/ALGORITHMS.md), [methodology](docs/RESEARCH.md), [paper outline](docs/PAPER_OUTLINE.md), [strategic alignment](docs/ALIGNMENT.md), and [walkthrough](docs/DEMO.md).

## Limitations
Illustrative synthetic assumptions and approximate proxy metrics, not real national readiness or forecasts; no actual Bahrain geography, network, facilities, topology, or procedures. Resource supports are abstract durable units. Confidence intervals quantify replications under the chosen model, not real-world validity; bounded metrics may have intervals extending beyond their range. No AI inference, ML, sensor data, government integration, or automatic real recovery. Simulation is in-memory; export for reproducibility. No claim of NCSC endorsement or production readiness.
