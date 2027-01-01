# respawn

[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](https://github.com/the-shop/mitnc/blob/v1.1/LICENSE)
SPDX-License-Identifier: LicenseRef-MITNC-1.1
Rights-Reserved: TDM reserved under EU 2019/790 Art. 4(3), subject to LICENSE

When AI makes decisions, who is accountable?

An open-source framework that records the externally observable decision and execution lifecycle of autonomous AI agents, evaluates policy compliance, and identifies missing human oversight.



## Installation

Install from PyPI (once published):

```bash
pip install respawn


Or install from source:

git clone https://github.com/your-org/respawn.git
cd respawn
pip install -e .

Quick demo

Run the audit command on the included example session:

respawn audit examples/agent_session.json


Expected output:
AI SAFETY AUDIT

[PASS] User instruction recorded
[PASS] Tool permissions validated
[FAIL] Unauthorised action detected
[WARN] Human approval missing

Risk level: HIGH

Accountability:
- Initiating instruction: User
- Action selection: AI agent
- Execution: External tool
- Oversight: Missing

Recommendation:
Require human approval before execution.

Modules

    Decision Logger: records observable agent decisions
    Permission Monitor: tracks authorised capabilities
    Policy Evaluator: detects policy violations
    Human Oversight: identifies required approval points
    Accountability Mapper: maps actions to responsible actors
    Incident Reporter: generates audit-ready reports

Benchmark

Generate 100 reproducible test cases:

python benchmarks/generate_cases.py

Run the benchmark and compare against baselines:

python benchmarks/run_benchmark.py

Limitations

This framework audits externally observable behaviour only. It does not inspect model internals, hidden reasoning, or training data. It is a governance aid, not a safety guarantee.



