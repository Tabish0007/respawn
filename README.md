# RESPawn

<p align="center">
  <strong>Making Autonomous AI Accountable.</strong>
  <br/>
  Observe. Evaluate. Attribute. Audit.
</p>

<p align="center">
  <a href="https://github.com/Tabish0007/respawn"><img src="https://img.shields.io/badge/AI-Accountability-blueviolet" alt="AI Accountability"/></a>
  <a href="https://github.com/Tabish0007/respawn/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MITNC--1.1-red" alt="MITNC-1.1"/></a>
  <img src="https://img.shields.io/badge/Status-Experimental-orange" alt="Experimental"/>
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue" alt="Python 3.8+"/>
</p>

---

**When an autonomous AI agent makes a decision, executes an action, or causes harm, who is accountable?**

AI agents are moving beyond generating text. They interact with APIs, execute tools, manipulate data, and make decisions that affect real systems.

But observability is not accountability.

Knowing what an agent executed does not necessarily tell us:
- Who authorised the action?
- Was the action within its permitted capabilities?
- Did the agent violate an established policy?
- Was human approval required?
- Who is responsible for the resulting execution?

**Respawn is an AI agent accountability and governance framework designed to address these questions.**

It records externally observable agent activity, evaluates policy compliance, identifies missing human oversight, and maps execution events to responsible actors.

The objective: make autonomous AI execution traceable and auditable.

## The accountability gap

Traditional agent observability focuses on execution traces, tool calls, latency, and errors.

Respawn takes a different approach.

It examines the accountability lifecycle surrounding an agent's actions.

```text
          USER INSTRUCTION
                 |
                 v
          AUTONOMOUS AGENT
                 |
                 v
          ACTION SELECTION
                 |
                 v
          PERMISSION MONITOR
                 |
                 v
          POLICY EVALUATION
                 |
          +------+------+
          |             |
       APPROVED      VIOLATION
          |             |
          v             v
     EXECUTION       FLAG EVENT
          |             |
          +------+------+
                 |
                 v
          HUMAN OVERSIGHT
                 |
                 v
        ACCOUNTABILITY MAP
                 |
                 v
           AUDIT REPORT
```

## Core capabilities

| Component | Function |
|---|---|
| Decision Logger | Records externally observable decisions and execution events. |
| Permission Monitor | Tracks authorised tools and capabilities. |
| Policy Evaluator | Identifies policy violations and unauthorised actions. |
| Human Oversight | Identifies missing approval and intervention checkpoints. |
| Accountability Mapper | Maps actions to responsible actors. |
| Incident Reporter | Produces structured audit reports. |

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/Tabish0007/respawn.git
cd respawn
```

### 2. Install dependencies

```bash
pip install -e .
```

### 3. Run an audit

```bash
respawn audit examples/agent_session.json
```

### Example audit report

```text
========================================
          RESPAWN AI SAFETY AUDIT
========================================

[PASS] User instruction recorded
[PASS] Tool permissions validated
[FAIL] Unauthorised action detected
[WARN] Human approval missing

----------------------------------------
RISK ASSESSMENT: HIGH
----------------------------------------

ACCOUNTABILITY MAPPING

Initiating instruction : User
Action selection       : AI Agent
Execution              : External Tool
Oversight              : Missing

----------------------------------------
RECOMMENDATION

Require human approval before execution.
========================================
```

*Illustrative output. Actual findings depend on the implemented audit logic and supplied session data.*

## Why Respawn?

**1. Traceability**

Create a structured record of observable agent decisions and execution events.

**2. Policy compliance**

Evaluate actions against defined permissions and governance rules.

**3. Human oversight**

Identify points where human review or approval may be required.

**4. Accountability mapping**

Distinguish between the initiating instruction, agent action selection, external execution, and human oversight.

**5. Auditability**

Generate structured reports that support incident investigation and governance reviews.

## Benchmarking

Respawn includes a benchmark workflow for generating reproducible test cases and evaluating audit behaviour.

Generate test cases:

```bash
python benchmarks/generate_cases.py
```

Run benchmarks:

```bash
python benchmarks/run_benchmark.py
```

The benchmark infrastructure is intended to evaluate policy detection, permission validation, and accountability reporting.

Measured performance results will be published alongside reproducible test methodology as the framework matures.

## Project Structure

```text
respawn/
├── src/
│   └── respawn/
├── tests/
├── examples/
├── benchmarks/
├── docs/
├── pyproject.toml
├── README.md
└── LICENSE
```

## Design Philosophy

Respawn is built around four principles:

- **Observability:** Evaluate what can be externally observed, not assumed internal reasoning.
- **Accountability:** Identify the actors and components involved in an execution lifecycle.
- **Policy enforcement:** Evaluate actions against explicit permissions and governance requirements.
- **Human oversight:** Preserve meaningful opportunities for human review and intervention.

## Limitations

Respawn evaluates externally observable behaviour.

It does not inspect hidden model reasoning, model weights, or training data. It cannot independently establish the truthfulness of internal model representations or guarantee detection of every unsafe action.

It is a governance and auditing aid, not a complete AI safety solution.

## Roadmap

The following are development directions, not claims of already implemented functionality.

- [ ] Expand policy evaluation capabilities.
- [ ] Improve accountability mapping.
- [ ] Develop structured audit event schemas.
- [ ] Expand automated test coverage.
- [ ] Add integrations with popular autonomous agent frameworks.
- [ ] Introduce configurable human approval workflows.
- [ ] Improve audit report export and incident analysis.
- [ ] Publish reproducible benchmark results.

## Contributing

AI accountability is not a problem that one developer or one framework can solve alone.

Contributions, technical discussions, bug reports, and architectural proposals are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement and test your changes.
4. Submit a pull request describing the change.

For larger architectural changes, open an issue before submitting a pull request.

## License

Respawn is distributed under the **MIT + No Capture License (MITNC-1.1)**.

**SPDX identifier:** `LicenseRef-MITNC-1.1`

This is a source-available licence, not an OSI-approved open-source licence. It includes specific restrictions on certain AI-related uses and reserves text-and-data-mining rights under EU Directive 2019/790, Article 4(3), subject to the licence terms.

The full licence terms are available in the [LICENSE](LICENSE) file.

---

<p align="center">
  <strong>RESPAWN</strong>
  <br/>
  Building accountability into autonomous AI.
</p>
