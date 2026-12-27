# SANAD | سند — Research experiment report

> Independent fictional research prototype; not an NCSC product, official endorsement, compliance assessment or operational decision tool.

## Experimental setup

Master seed: 42
Replications per strategy: 20
Synthetic configuration: {"interval_minutes": 15, "name": "Fictional national resilience exercise", "organisations": [], "organisations_per_sector": 2, "require_approval": false, "resource_scale": 1.0, "scenario": "combined", "seed": 42, "severity": 3, "steps": 24, "strategy": "hybrid", "uncertainty": 1.0}
Exact derived seeds: [2746317213, 478163327, 107420369, 3184935163, 1181241943, 1051802512, 958682846, 599310825, 3163119785, 440213415, 2906402157, 3181143731, 3831882064, 2342331444, 373399426, 2536146025, 1812140441, 136505587, 127978094, 402418010]

Decision mode: automatic policy decisions inside the fictional simulation only; human-approval pause disabled for complete benchmarks.

All displayed metrics and intervals are obtained from the supplied experiment. The same master seed produces the same derived seeds for every strategy.

## Observed strategy outcomes

Mean and two-sided approximate Student-t 95% interval; unavailable values are not zero.

| Strategy | Metric | Unit | Mean | 95% interval | P50 | P95 | n |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Centralised | Mean availability | % | 93.17 | 92.446 – 93.893 | 93.087 | 95.591 | 20 |
| Centralised | Model resilience indicator | % | 93.333 | 92.663 – 94.004 | 93.258 | 95.544 | 20 |
| Centralised | Disruption work cleared | % | 85.767 | 84.447 – 87.088 | 85.375 | 89.834 | 20 |
| Centralised | Mean first recovery duration (completed only) | min | 49.525 | 47.466 – 51.584 | 49.75 | 55.6 | 20 |
| Centralised | Organisations with observed first recovery | count | 11 | 10.66 – 11.34 | 11 | 12 | 20 |
| Centralised | Organisations with censored first recovery | count | 1.75 | 1.352 – 2.148 | 2 | 3 | 20 |
| Centralised | Trial has at least one observed first recovery (fraction of trials) | fraction | 1 | 1 – 1 | 1 | 1 | 20 |
| Centralised | Share of affected organisations with observed first recovery | fraction | 0.866 | 0.837 – 0.896 | 0.846 | 1 | 20 |
| Centralised | Availability disparity (fairness proxy, lower is narrower) | pp | 38.857 | 33.067 – 44.647 | 34.996 | 56.5 | 20 |
| Centralised | Availability parity proxy (100 minus disparity) | /100 | 61.143 | 55.353 – 66.933 | 65.004 | 75.654 | 20 |
| Centralised | Transferred units (coordination overhead proxy) | units | 36.5 | 29 – 44 | 40.5 | 59.15 | 20 |
| Centralised | Transfer count | count | 5.7 | 4.658 – 6.742 | 6 | 9 | 20 |
| Centralised | Final unmet work demand | units | 160.45 | 144.089 – 176.811 | 158.5 | 211.1 | 20 |
| Centralised | Mean approved-request decision wait | min | 48.641 | 45.792 – 51.49 | 48.375 | 60 | 20 |
| Centralised | Resolution share | % | 69.36 | 61.236 – 77.485 | 69.615 | 86.428 | 20 |
| Centralised | Model resource utilisation | % | 8.771 | 8.291 – 9.251 | 8.503 | 10.269 | 20 |
| Centralised | Average model service loss | % | 1.605 | 1.467 – 1.742 | 1.613 | 2.126 | 20 |
| Centralised | Generated disruption work | units | 1,130.45 | 1,068.584 – 1,192.316 | 1,127.5 | 1,335.9 | 20 |
| Centralised | Recovered disruption work | units | 970 | 913.131 – 1,026.869 | 967.5 | 1,138.85 | 20 |
| Centralised | Current service shortfall | units | 28.686 | 21.42 – 35.951 | 29.917 | 46.728 | 20 |
| Centralised | Request count | count | 8.25 | 6.936 – 9.564 | 8 | 13.05 | 20 |
| Centralised | Approved requests | count | 5.7 | 4.658 – 6.742 | 6 | 9 | 20 |
| Centralised | Rejected requests | count | 0 | 0 – 0 | 0 | 0 | 20 |
| Centralised | Pending requests | count | 2.55 | 1.915 – 3.185 | 3 | 5 | 20 |
| Centralised | Organisations affected | count | 12.75 | 12.227 – 13.273 | 13 | 14.05 | 20 |
| Centralised | Organisations recovered | count | 7.8 | 7.261 – 8.339 | 8 | 9.05 | 20 |
| Centralised | Resource units | units | 354.9 | 334.49 – 375.31 | 350 | 436.05 | 20 |
| Decentralised | Mean availability | % | 92.955 | 92.263 – 93.647 | 92.823 | 94.873 | 20 |
| Decentralised | Model resilience indicator | % | 93.222 | 92.616 – 93.828 | 93.089 | 94.964 | 20 |
| Decentralised | Disruption work cleared | % | 85.472 | 84.297 – 86.647 | 85.526 | 89.089 | 20 |
| Decentralised | Mean first recovery duration (completed only) | min | 49.532 | 47.431 – 51.633 | 50 | 56.288 | 20 |
| Decentralised | Organisations with observed first recovery | count | 11 | 10.66 – 11.34 | 11 | 12 | 20 |
| Decentralised | Organisations with censored first recovery | count | 1.75 | 1.352 – 2.148 | 2 | 3 | 20 |
| Decentralised | Trial has at least one observed first recovery (fraction of trials) | fraction | 1 | 1 – 1 | 1 | 1 | 20 |
| Decentralised | Share of affected organisations with observed first recovery | fraction | 0.866 | 0.837 – 0.896 | 0.846 | 1 | 20 |
| Decentralised | Availability disparity (fairness proxy, lower is narrower) | pp | 40.449 | 34.863 – 46.034 | 36.014 | 56.62 | 20 |
| Decentralised | Availability parity proxy (100 minus disparity) | /100 | 59.551 | 53.966 – 65.137 | 63.986 | 75.075 | 20 |
| Decentralised | Transferred units (coordination overhead proxy) | units | 33.45 | 26.746 – 40.154 | 34 | 49.75 | 20 |
| Decentralised | Transfer count | count | 5.75 | 4.688 – 6.812 | 6 | 9.05 | 20 |
| Decentralised | Final unmet work demand | units | 164.15 | 148.566 – 179.734 | 167.5 | 211.4 | 20 |
| Decentralised | Mean approved-request decision wait | min | 31.647 | 28.673 – 34.621 | 32.572 | 39.3 | 20 |
| Decentralised | Resolution share | % | 69.576 | 62.178 – 76.974 | 73.864 | 85.873 | 20 |
| Decentralised | Model resource utilisation | % | 8.915 | 8.419 – 9.411 | 8.626 | 10.149 | 20 |
| Decentralised | Average model service loss | % | 1.614 | 1.472 – 1.756 | 1.607 | 2.123 | 20 |
| Decentralised | Generated disruption work | units | 1,130.45 | 1,068.584 – 1,192.316 | 1,127.5 | 1,335.9 | 20 |
| Decentralised | Recovered disruption work | units | 966.3 | 911.3 – 1,021.3 | 962.5 | 1,138.15 | 20 |
| Decentralised | Current service shortfall | units | 29.872 | 23.105 – 36.638 | 30.254 | 48.008 | 20 |
| Decentralised | Request count | count | 8.1 | 6.996 – 9.204 | 8 | 12 | 20 |
| Decentralised | Approved requests | count | 5.75 | 4.688 – 6.812 | 6 | 9.05 | 20 |
| Decentralised | Rejected requests | count | 0 | 0 – 0 | 0 | 0 | 20 |
| Decentralised | Pending requests | count | 2.35 | 1.888 – 2.812 | 2.5 | 4 | 20 |
| Decentralised | Organisations affected | count | 12.75 | 12.227 – 13.273 | 13 | 14.05 | 20 |
| Decentralised | Organisations recovered | count | 7.8 | 7.261 – 8.339 | 8 | 9.05 | 20 |
| Decentralised | Resource units | units | 354.9 | 334.49 – 375.31 | 350 | 436.05 | 20 |
| Hybrid | Mean availability | % | 92.966 | 92.269 – 93.663 | 92.823 | 94.919 | 20 |
| Hybrid | Model resilience indicator | % | 93.231 | 92.622 – 93.839 | 93.09 | 94.964 | 20 |
| Hybrid | Disruption work cleared | % | 85.493 | 84.315 – 86.671 | 85.526 | 89.089 | 20 |
| Hybrid | Mean first recovery duration (completed only) | min | 49.532 | 47.431 – 51.633 | 50 | 56.288 | 20 |
| Hybrid | Organisations with observed first recovery | count | 11 | 10.66 – 11.34 | 11 | 12 | 20 |
| Hybrid | Organisations with censored first recovery | count | 1.75 | 1.352 – 2.148 | 2 | 3 | 20 |
| Hybrid | Trial has at least one observed first recovery (fraction of trials) | fraction | 1 | 1 – 1 | 1 | 1 | 20 |
| Hybrid | Share of affected organisations with observed first recovery | fraction | 0.866 | 0.837 – 0.896 | 0.846 | 1 | 20 |
| Hybrid | Availability disparity (fairness proxy, lower is narrower) | pp | 40.333 | 34.683 – 45.984 | 36.014 | 56.62 | 20 |
| Hybrid | Availability parity proxy (100 minus disparity) | /100 | 59.667 | 54.016 – 65.317 | 63.986 | 75.075 | 20 |
| Hybrid | Transferred units (coordination overhead proxy) | units | 34.15 | 27.364 – 40.936 | 35 | 51.65 | 20 |
| Hybrid | Transfer count | count | 5.95 | 4.893 – 7.007 | 6 | 9.05 | 20 |
| Hybrid | Final unmet work demand | units | 163.9 | 148.305 – 179.495 | 166.5 | 211.4 | 20 |
| Hybrid | Mean approved-request decision wait | min | 31.846 | 28.929 – 34.764 | 32.75 | 39.3 | 20 |
| Hybrid | Resolution share | % | 69.049 | 61.822 – 76.277 | 72.727 | 87.569 | 20 |
| Hybrid | Model resource utilisation | % | 8.91 | 8.412 – 9.409 | 8.626 | 10.169 | 20 |
| Hybrid | Average model service loss | % | 1.613 | 1.471 – 1.755 | 1.607 | 2.123 | 20 |
| Hybrid | Generated disruption work | units | 1,130.45 | 1,068.584 – 1,192.316 | 1,127.5 | 1,335.9 | 20 |
| Hybrid | Recovered disruption work | units | 966.55 | 911.492 – 1,021.608 | 962.5 | 1,138.15 | 20 |
| Hybrid | Current service shortfall | units | 29.771 | 22.934 – 36.609 | 30.254 | 48.008 | 20 |
| Hybrid | Request count | count | 8.5 | 7.309 – 9.691 | 9 | 12.05 | 20 |
| Hybrid | Approved requests | count | 5.95 | 4.893 – 7.007 | 6 | 9.05 | 20 |
| Hybrid | Rejected requests | count | 0 | 0 – 0 | 0 | 0 | 20 |
| Hybrid | Pending requests | count | 2.55 | 2.014 – 3.086 | 3 | 4.05 | 20 |
| Hybrid | Organisations affected | count | 12.75 | 12.227 – 13.273 | 13 | 14.05 | 20 |
| Hybrid | Organisations recovered | count | 7.8 | 7.261 – 8.339 | 8 | 9.05 | 20 |
| Hybrid | Resource units | units | 354.9 | 334.49 – 375.31 | 350 | 436.05 | 20 |
| Independent | Mean availability | % | 92.973 | 92.267 – 93.678 | 93.029 | 95.121 | 20 |
| Independent | Model resilience indicator | % | 93.219 | 92.582 – 93.857 | 92.88 | 95.213 | 20 |
| Independent | Disruption work cleared | % | 85.484 | 84.247 – 86.721 | 85.438 | 88.873 | 20 |
| Independent | Mean first recovery duration (completed only) | min | 50.547 | 48.234 – 52.859 | 50.625 | 57.55 | 20 |
| Independent | Organisations with observed first recovery | count | 11 | 10.66 – 11.34 | 11 | 12 | 20 |
| Independent | Organisations with censored first recovery | count | 1.75 | 1.352 – 2.148 | 2 | 3 | 20 |
| Independent | Trial has at least one observed first recovery (fraction of trials) | fraction | 1 | 1 – 1 | 1 | 1 | 20 |
| Independent | Share of affected organisations with observed first recovery | fraction | 0.866 | 0.837 – 0.896 | 0.846 | 1 | 20 |
| Independent | Availability disparity (fairness proxy, lower is narrower) | pp | 39.891 | 34.065 – 45.716 | 34.996 | 58.264 | 20 |
| Independent | Availability parity proxy (100 minus disparity) | /100 | 60.109 | 54.284 – 65.935 | 65.004 | 75.46 | 20 |
| Independent | Transferred units (coordination overhead proxy) | units | 0 | 0 – 0 | 0 | 0 | 20 |
| Independent | Transfer count | count | 0 | 0 – 0 | 0 | 0 | 20 |
| Independent | Final unmet work demand | units | 163.7 | 148.068 – 179.332 | 164 | 215.45 | 20 |
| Independent | Mean approved-request decision wait | min | unavailable | unavailable – unavailable | unavailable | unavailable | 0 |
| Independent | Resolution share | % | 0 | 0 – 0 | 0 | 0 | 20 |
| Independent | Model resource utilisation | % | 9.013 | 8.507 – 9.519 | 8.745 | 10.44 | 20 |
| Independent | Average model service loss | % | 1.661 | 1.521 – 1.802 | 1.659 | 2.164 | 20 |
| Independent | Generated disruption work | units | 1,130.45 | 1,068.584 – 1,192.316 | 1,127.5 | 1,335.9 | 20 |
| Independent | Recovered disruption work | units | 966.75 | 910.191 – 1,023.309 | 957.5 | 1,146.3 | 20 |
| Independent | Current service shortfall | units | 29.963 | 22.833 – 37.094 | 31.117 | 48.058 | 20 |
| Independent | Request count | count | 0 | 0 – 0 | 0 | 0 | 20 |
| Independent | Approved requests | count | 0 | 0 – 0 | 0 | 0 | 20 |
| Independent | Rejected requests | count | 0 | 0 – 0 | 0 | 0 | 20 |
| Independent | Pending requests | count | 0 | 0 – 0 | 0 | 0 | 20 |
| Independent | Organisations affected | count | 12.75 | 12.227 – 13.273 | 13 | 14.05 | 20 |
| Independent | Organisations recovered | count | 7.8 | 7.261 – 8.339 | 8 | 9.05 | 20 |
| Independent | Resource units | units | 354.9 | 334.49 – 375.31 | 350 | 436.05 | 20 |
| Cooperative | Mean availability | % | 93.349 | 92.637 – 94.062 | 93.22 | 95.6 | 20 |
| Cooperative | Model resilience indicator | % | 93.506 | 92.832 – 94.18 | 93.258 | 95.717 | 20 |
| Cooperative | Disruption work cleared | % | 86.188 | 84.84 – 87.535 | 86.264 | 90.293 | 20 |
| Cooperative | Mean first recovery duration (completed only) | min | 46.973 | 44.829 – 49.117 | 46.932 | 53.763 | 20 |
| Cooperative | Organisations with observed first recovery | count | 11 | 10.66 – 11.34 | 11 | 12 | 20 |
| Cooperative | Organisations with censored first recovery | count | 1.75 | 1.352 – 2.148 | 2 | 3 | 20 |
| Cooperative | Trial has at least one observed first recovery (fraction of trials) | fraction | 1 | 1 – 1 | 1 | 1 | 20 |
| Cooperative | Share of affected organisations with observed first recovery | fraction | 0.866 | 0.837 – 0.896 | 0.846 | 1 | 20 |
| Cooperative | Availability disparity (fairness proxy, lower is narrower) | pp | 38.518 | 32.55 – 44.486 | 34.996 | 56.5 | 20 |
| Cooperative | Availability parity proxy (100 minus disparity) | /100 | 61.482 | 55.514 – 67.45 | 65.004 | 77.393 | 20 |
| Cooperative | Transferred units (coordination overhead proxy) | units | 40.2 | 31.534 – 48.866 | 41.5 | 69.4 | 20 |
| Cooperative | Transfer count | count | 6.55 | 5.231 – 7.869 | 6 | 12 | 20 |
| Cooperative | Final unmet work demand | units | 155.7 | 139.315 – 172.085 | 153.5 | 210.6 | 20 |
| Cooperative | Mean approved-request decision wait | min | 16.896 | 13.938 – 19.854 | 15.834 | 30 | 20 |
| Cooperative | Resolution share | % | 78.322 | 70.074 – 86.571 | 80 | 100 | 20 |
| Cooperative | Model resource utilisation | % | 8.781 | 8.298 – 9.265 | 8.582 | 10.345 | 20 |
| Cooperative | Average model service loss | % | 1.474 | 1.344 – 1.605 | 1.472 | 1.997 | 20 |
| Cooperative | Generated disruption work | units | 1,130.45 | 1,068.584 – 1,192.316 | 1,127.5 | 1,335.9 | 20 |
| Cooperative | Recovered disruption work | units | 974.75 | 917.661 – 1,031.839 | 972.5 | 1,145.45 | 20 |
| Cooperative | Current service shortfall | units | 27.309 | 20.046 – 34.572 | 28.917 | 45.588 | 20 |
| Cooperative | Request count | count | 8.25 | 6.936 – 9.564 | 8 | 13.05 | 20 |
| Cooperative | Approved requests | count | 6.55 | 5.231 – 7.869 | 6 | 12 | 20 |
| Cooperative | Rejected requests | count | 0 | 0 – 0 | 0 | 0 | 20 |
| Cooperative | Pending requests | count | 1.7 | 1.172 – 2.228 | 2 | 3.05 | 20 |
| Cooperative | Organisations affected | count | 12.75 | 12.227 – 13.273 | 13 | 14.05 | 20 |
| Cooperative | Organisations recovered | count | 7.8 | 7.261 – 8.339 | 8 | 9.05 | 20 |
| Cooperative | Resource units | units | 354.9 | 334.49 – 375.31 | 350 | 436.05 | 20 |

## Paired-seed differences

Reference: Centralised

Differences are variant minus reference for equal trial seeds. Positive values do not necessarily indicate improvement.

| Strategy | Metric | Mean paired difference | 95% interval | n |
| --- | --- | --- | --- | --- |
| Decentralised | Mean availability | -0.214 | -0.412 – -0.016 | 20 |
| Decentralised | Disruption work cleared | -0.296 | -0.738 – 0.146 | 20 |
| Decentralised | Mean first recovery duration (completed only) | 0.007 | -0.592 – 0.605 | 20 |
| Decentralised | Organisations with observed first recovery | 0 | 0 – 0 | 20 |
| Decentralised | Organisations with censored first recovery | 0 | 0 – 0 | 20 |
| Decentralised | Share of affected organisations with observed first recovery | 0 | 0 – 0 | 20 |
| Decentralised | Availability disparity (fairness proxy, lower is narrower) | 1.592 | 0.237 – 2.946 | 20 |
| Decentralised | Transferred units (coordination overhead proxy) | -3.05 | -6.396 – 0.296 | 20 |
| Decentralised | Final unmet work demand | 3.7 | -1.529 – 8.929 | 20 |
| Decentralised | Mean approved-request decision wait | -16.994 | -20.638 – -13.35 | 20 |
| Hybrid | Mean availability | -0.203 | -0.393 – -0.014 | 20 |
| Hybrid | Disruption work cleared | -0.275 | -0.7 – 0.151 | 20 |
| Hybrid | Mean first recovery duration (completed only) | 0.007 | -0.592 – 0.605 | 20 |
| Hybrid | Organisations with observed first recovery | 0 | 0 – 0 | 20 |
| Hybrid | Organisations with censored first recovery | 0 | 0 – 0 | 20 |
| Hybrid | Share of affected organisations with observed first recovery | 0 | 0 – 0 | 20 |
| Hybrid | Availability disparity (fairness proxy, lower is narrower) | 1.477 | 0.24 – 2.713 | 20 |
| Hybrid | Transferred units (coordination overhead proxy) | -2.35 | -5.59 – 0.89 | 20 |
| Hybrid | Final unmet work demand | 3.45 | -1.573 – 8.473 | 20 |
| Hybrid | Mean approved-request decision wait | -16.795 | -20.544 – -13.045 | 20 |
| Independent | Mean availability | -0.197 | -0.337 – -0.057 | 20 |
| Independent | Disruption work cleared | -0.284 | -0.633 – 0.066 | 20 |
| Independent | Mean first recovery duration (completed only) | 1.021 | 0.254 – 1.789 | 20 |
| Independent | Organisations with observed first recovery | 0 | 0 – 0 | 20 |
| Independent | Organisations with censored first recovery | 0 | 0 – 0 | 20 |
| Independent | Share of affected organisations with observed first recovery | 0 | 0 – 0 | 20 |
| Independent | Availability disparity (fairness proxy, lower is narrower) | 1.034 | 0.102 – 1.966 | 20 |
| Independent | Transferred units (coordination overhead proxy) | -36.5 | -44 – -29 | 20 |
| Independent | Final unmet work demand | 3.25 | -0.552 – 7.052 | 20 |
| Independent | Mean approved-request decision wait | unavailable | unavailable – unavailable | 0 |
| Cooperative | Mean availability | 0.18 | 0.085 – 0.275 | 20 |
| Cooperative | Disruption work cleared | 0.42 | 0.209 – 0.632 | 20 |
| Cooperative | Mean first recovery duration (completed only) | -2.552 | -3.408 – -1.697 | 20 |
| Cooperative | Organisations with observed first recovery | 0 | 0 – 0 | 20 |
| Cooperative | Organisations with censored first recovery | 0 | 0 – 0 | 20 |
| Cooperative | Share of affected organisations with observed first recovery | 0 | 0 – 0 | 20 |
| Cooperative | Availability disparity (fairness proxy, lower is narrower) | -0.339 | -0.984 – 0.307 | 20 |
| Cooperative | Transferred units (coordination overhead proxy) | 3.7 | 1.585 – 5.815 | 20 |
| Cooperative | Final unmet work demand | -4.75 | -7.087 – -2.413 | 20 |
| Cooperative | Mean approved-request decision wait | -31.745 | -32.896 – -30.594 | 20 |

## Resource conservation checks

| Strategy | Passed | Failed | Unknown |
| --- | --- | --- | --- |
| Centralised | 20 | 0 | 0 |
| Decentralised | 20 | 0 | 0 |
| Hybrid | 20 | 0 | 0 |
| Independent | 20 | 0 | 0 |
| Cooperative | 20 | 0 | 0 |

## Sensitivity experiment

| Factor | Value | Baseline | Metric | Mean | 95% interval | n |
| --- | --- | --- | --- | --- | --- | --- |
| Resource scale | 0.75 | 1.0 | Mean availability | 91.222 | 89.768 – 92.677 | 8 |
| Resource scale | 0.75 | 1.0 | Disruption work cleared | 82.56 | 79.83 – 85.291 | 8 |
| Resource scale | 0.75 | 1.0 | Mean first recovery duration (completed only) | 52.758 | 47.48 – 58.037 | 8 |
| Resource scale | 0.75 | 1.0 | Organisations with observed first recovery | 11.125 | 10.427 – 11.823 | 8 |
| Resource scale | 0.75 | 1.0 | Organisations with censored first recovery | 1.75 | 1.009 – 2.491 | 8 |
| Resource scale | 0.75 | 1.0 | Share of affected organisations with observed first recovery | 0.868 | 0.812 – 0.925 | 8 |
| Resource scale | 0.75 | 1.0 | Availability disparity (fairness proxy, lower is narrower) | 49.09 | 38.232 – 59.949 | 8 |
| Resource scale | 0.75 | 1.0 | Transferred units (coordination overhead proxy) | 58.75 | 45.144 – 72.356 | 8 |
| Resource scale | 0.75 | 1.0 | Final unmet work demand | 193.25 | 158.05 – 228.45 | 8 |
| Resource scale | 0.75 | 1.0 | Mean approved-request decision wait | 33.536 | 30.433 – 36.639 | 8 |
| Resource scale | 1 | 1.0 | Mean availability | 92.169 | 90.813 – 93.525 | 8 |
| Resource scale | 1 | 1.0 | Disruption work cleared | 84.997 | 82.763 – 87.231 | 8 |
| Resource scale | 1 | 1.0 | Mean first recovery duration (completed only) | 48.568 | 43.531 – 53.606 | 8 |
| Resource scale | 1 | 1.0 | Organisations with observed first recovery | 11.125 | 10.427 – 11.823 | 8 |
| Resource scale | 1 | 1.0 | Organisations with censored first recovery | 1.75 | 1.009 – 2.491 | 8 |
| Resource scale | 1 | 1.0 | Share of affected organisations with observed first recovery | 0.868 | 0.812 – 0.925 | 8 |
| Resource scale | 1 | 1.0 | Availability disparity (fairness proxy, lower is narrower) | 46.386 | 36.324 – 56.447 | 8 |
| Resource scale | 1 | 1.0 | Transferred units (coordination overhead proxy) | 36.375 | 26.253 – 46.497 | 8 |
| Resource scale | 1 | 1.0 | Final unmet work demand | 166.75 | 134.705 – 198.795 | 8 |
| Resource scale | 1 | 1.0 | Mean approved-request decision wait | 33.109 | 31 – 35.219 | 8 |
| Resource scale | 1.25 | 1.0 | Mean availability | 92.686 | 91.309 – 94.064 | 8 |
| Resource scale | 1.25 | 1.0 | Disruption work cleared | 86.248 | 83.935 – 88.56 | 8 |
| Resource scale | 1.25 | 1.0 | Mean first recovery duration (completed only) | 45.886 | 41.15 – 50.622 | 8 |
| Resource scale | 1.25 | 1.0 | Organisations with observed first recovery | 11.125 | 10.427 – 11.823 | 8 |
| Resource scale | 1.25 | 1.0 | Organisations with censored first recovery | 1.75 | 1.009 – 2.491 | 8 |
| Resource scale | 1.25 | 1.0 | Share of affected organisations with observed first recovery | 0.868 | 0.812 – 0.925 | 8 |
| Resource scale | 1.25 | 1.0 | Availability disparity (fairness proxy, lower is narrower) | 44.459 | 33.88 – 55.038 | 8 |
| Resource scale | 1.25 | 1.0 | Transferred units (coordination overhead proxy) | 23.125 | 14.419 – 31.831 | 8 |
| Resource scale | 1.25 | 1.0 | Final unmet work demand | 153 | 120.456 – 185.544 | 8 |
| Resource scale | 1.25 | 1.0 | Mean approved-request decision wait | 32.688 | 28.032 – 37.343 | 8 |
| Uncertainty | 0 | 1.0 | Mean availability | 92.724 | 91.64 – 93.807 | 8 |
| Uncertainty | 0 | 1.0 | Disruption work cleared | 85.841 | 84.025 – 87.656 | 8 |
| Uncertainty | 0 | 1.0 | Mean first recovery duration (completed only) | 50.293 | 45.961 – 54.625 | 8 |
| Uncertainty | 0 | 1.0 | Organisations with observed first recovery | 11.125 | 10.427 – 11.823 | 8 |
| Uncertainty | 0 | 1.0 | Organisations with censored first recovery | 1.75 | 1.009 – 2.491 | 8 |
| Uncertainty | 0 | 1.0 | Share of affected organisations with observed first recovery | 0.868 | 0.812 – 0.925 | 8 |
| Uncertainty | 0 | 1.0 | Availability disparity (fairness proxy, lower is narrower) | 38.817 | 31.075 – 46.558 | 8 |
| Uncertainty | 0 | 1.0 | Transferred units (coordination overhead proxy) | 39.5 | 28.69 – 50.31 | 8 |
| Uncertainty | 0 | 1.0 | Final unmet work demand | 158.75 | 131.994 – 185.506 | 8 |
| Uncertainty | 0 | 1.0 | Mean approved-request decision wait | 33.177 | 29.869 – 36.486 | 8 |
| Uncertainty | 1 | 1.0 | Mean availability | 92.169 | 90.813 – 93.525 | 8 |
| Uncertainty | 1 | 1.0 | Disruption work cleared | 84.997 | 82.763 – 87.231 | 8 |
| Uncertainty | 1 | 1.0 | Mean first recovery duration (completed only) | 48.568 | 43.531 – 53.606 | 8 |
| Uncertainty | 1 | 1.0 | Organisations with observed first recovery | 11.125 | 10.427 – 11.823 | 8 |
| Uncertainty | 1 | 1.0 | Organisations with censored first recovery | 1.75 | 1.009 – 2.491 | 8 |
| Uncertainty | 1 | 1.0 | Share of affected organisations with observed first recovery | 0.868 | 0.812 – 0.925 | 8 |
| Uncertainty | 1 | 1.0 | Availability disparity (fairness proxy, lower is narrower) | 46.386 | 36.324 – 56.447 | 8 |
| Uncertainty | 1 | 1.0 | Transferred units (coordination overhead proxy) | 36.375 | 26.253 – 46.497 | 8 |
| Uncertainty | 1 | 1.0 | Final unmet work demand | 166.75 | 134.705 – 198.795 | 8 |
| Uncertainty | 1 | 1.0 | Mean approved-request decision wait | 33.109 | 31 – 35.219 | 8 |
| Uncertainty | 2 | 1.0 | Mean availability | 91.594 | 89.605 – 93.584 | 8 |
| Uncertainty | 2 | 1.0 | Disruption work cleared | 83.888 | 80.232 – 87.544 | 8 |
| Uncertainty | 2 | 1.0 | Mean first recovery duration (completed only) | 46.386 | 41.268 – 51.505 | 8 |
| Uncertainty | 2 | 1.0 | Organisations with observed first recovery | 11.125 | 10.427 – 11.823 | 8 |
| Uncertainty | 2 | 1.0 | Organisations with censored first recovery | 1.75 | 1.009 – 2.491 | 8 |
| Uncertainty | 2 | 1.0 | Share of affected organisations with observed first recovery | 0.868 | 0.812 – 0.925 | 8 |
| Uncertainty | 2 | 1.0 | Availability disparity (fairness proxy, lower is narrower) | 54.822 | 41.416 – 68.227 | 8 |
| Uncertainty | 2 | 1.0 | Transferred units (coordination overhead proxy) | 38.75 | 26.126 – 51.374 | 8 |
| Uncertainty | 2 | 1.0 | Final unmet work demand | 177.5 | 129.777 – 225.223 | 8 |
| Uncertainty | 2 | 1.0 | Mean approved-request decision wait | 35.159 | 30.746 – 39.571 | 8 |

Only one factor was changed per condition using matched seeds; differences depend on this fictional model.

## Interpretation and human review

Inspect the trade-offs across availability, recovery, disparity, transfer workload, unmet demand and decision delay. No single winning policy is inferred; changing outcomes alone does not prove a real-world causal effect.
Keep the exact configuration, raw CSV rows and seeds for reproduction. Any proposed policy requires an authorised human review; the software cannot approve or execute real transfers.

## Research limitations

- All organisations, incidents, capacities, resource allocations and outputs are fictional. No actual Bahrain infrastructure or data.
- Student-t 95% intervals describe the simulated mean across replications under the specified assumptions; they are not forecasts of real-world uncertainty. They may extend beyond natural metric bounds.
- The model uses paired seeds, not necessarily identical internal random draws if policy branches execute differently.
- Availability disparity and parity are mathematical distribution proxies, not a legal, ethical or normative fairness determination.
- Transferred units and transfer count proxy coordination overhead; neither is the actual cost or burden of intervention.
- Decision wait measures resolved approved requests; it does not establish waiting time for censored pending or rejected requests.
- First recovery duration runs from an organisation’s first affected tick through its first fully restored tick, inclusive. Later episodes do not revise that duration. Censored organisations are excluded from the mean; zero observed completions gives null. Interpret duration only alongside observation/censoring counts and proportions.
- Comparisons use automatic decisions inside the fictional model only; human-approval pause is disabled for repeatable complete runs. This executes no real-world action.
- Sensitivity is one-factor-at-a-time, not a global sensitivity or causal analysis. No policy is validated, recommended for automatic execution or endorsed.
