# Respawn

**An accountability framework for autonomous AI agents.**

When an AI agent makes a decision and executes an action, the execution trail alone does not establish who authorised it, whether it was permitted, or where human oversight was missing.

Respawn provides a framework for recording externally observable agent activity, evaluating policy compliance, identifying missing human oversight, and mapping actions to responsible actors.

The project focuses on a practical question: how can the actions of autonomous AI agents be made traceable and auditable?

## What it does

Respawn examines the observable lifecycle of an agent action, from the initiating instruction to external execution and subsequent oversight.

The framework currently focuses on six areas:

| Component | Description |
|---|---|
| Decision Logger | Records observable agent decisions and execution events. |
| Permission Monitor | Tracks authorised tools and capabilities. |
| Policy Evaluator | Identifies policy violations and unauthorised actions. |
| Human Oversight | Identifies missing approval and intervention points. |
| Accountability Mapper | Maps execution events to responsible actors. |
| Incident Reporter | Generates structured audit reports. |

## Installation

Clone the repository:

```bash
git clone https://github.com/Tabish0007/respawn.git
cd respawn
```

Install from source:

```bash
pip install -e .
```

## Usage

Run an audit against the included example session:

```bash
respawn audit examples/agent_session.json
```

Example audit output:

```text
RESPAWN AI SAFETY AUDIT

[PASS] User instruction recorded
[PASS] Tool permissions validated
[FAIL] Unauthorised action detected
[WARN] Human approval missing

Risk level: HIGH

Accountability:
  Initiating instruction: User
  Action selection: AI agent
  Execution: External tool
  Oversight: Missing

Recommendation:
  Require human approval before execution.
```

The output above illustrates the intended reporting format. Actual findings depend on the implemented audit logic and input session.

## Architecture

Respawn separates the accountability process into distinct responsibilities:

1. Record externally observable agent activity.
2. Evaluate actions against configured permissions.
3. Identify policy violations.
4. Identify points requiring human approval or intervention.
5. Associate execution events with responsible actors.
6. Produce a structured audit report.

The framework is designed to distinguish between an initiating instruction, an agent's action selection, an external tool's execution, and the availability of human oversight.

## Benchmarking

Generate reproducible test cases:

```bash
python benchmarks/generate_cases.py
```

Run the benchmark:

```bash
python benchmarks/run_benchmark.py
```

The benchmark infrastructure is intended to evaluate policy detection, permission validation, and accountability reporting. Performance claims should be based on measured results and documented test conditions.

## Project structure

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

## Limitations

Respawn evaluates externally observable behaviour. It does not inspect model internals, hidden reasoning, model weights, or training data.

It cannot independently establish whether an agent's internal reasoning was correct, nor does it guarantee detection of every unsafe action.

The framework is intended to support AI governance, auditing, and incident investigation. It does not replace security testing, human review, or a comprehensive AI safety programme.

## Development roadmap

Planned areas of development include:

- Expanded policy evaluation.
- More comprehensive accountability mapping.
- Structured audit event schemas.
- Additional test coverage.
- Integration with external agent frameworks.
- Configurable human approval workflows.
- Audit report export and incident analysis.
- Reproducible benchmark reporting.

These are development objectives, not claims of existing functionality.

## Contributing

Contributions are welcome.

Bug reports, technical feedback, documentation improvements, and proposals for additional audit capabilities are useful.

For substantial architectural changes, open an issue to discuss the proposal before submitting a pull request.

## License

Respawn is distributed under the MIT + No Capture License (MITNC-1.1).

SPDX identifier: `LicenseRef-MITNC-1.1`

The licence reserves text-and-data-mining rights under Article 4(3) of EU Directive 2019/790 and includes additional restrictions described in the licence text.

See [LICENSE](LICENSE) for the complete terms.

---

Respawn is an experimental project focused on the accountability and governance of autonomous AI systems.
