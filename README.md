# Respawn

Post-hoc audit and reporting tool for autonomous AI agent sessions.

## Overview

Respawn examines JSON session logs to identify accountability gaps, permission violations, and missing human oversight. It operates as a reporting tool only—it does not intercept execution, block actions, or enforce runtime policy.

## Current Functionality

- **JSON Session Audit**: Analyze agent session logs in JSON format
- **Permission Checks**: Validate actions against configured permission lists
- **High-Risk Tool Detection**: Identify calls to send_email, transfer_funds, delete_file, and execute_code
- **Approval Reporting**: Flag executed high-risk calls that lack human approval
- **Risk Classification**: Assign HIGH, MEDIUM, or LOW risk levels to sessions
- **CLI Output**: Text and JSON (--json flag) reporting formats

## Installation

```bash
git clone https://github.com/Tabish0007/respawn.git
cd respawn
python -m pip install -e .
```

## Usage

Audit a session file:

```bash
respawn audit examples/agent_session.json
```

Generate JSON output:

```bash
respawn audit examples/agent_session.json --json
```

## Scope

Respawn is designed for post-hoc analysis and reporting. It does not:
- Intercept or block agent execution
- Enforce runtime policy
- Provide real-time monitoring
- Prevent unsafe actions

Use Respawn to audit completed sessions and identify accountability gaps.

## Benchmarking

The repository includes benchmark infrastructure for evaluating detection performance. Run benchmarks from the `benchmarks/` directory.

## Limitations

See `docs/limitations.md` for detailed constraints and known gaps.

## Planned Features

The following are development objectives, not current functionality:

- Structured schema validation for session events
- Malformed event handling
- Formal event specification (identity, timestamps, permissions, approvals, delegation)
- Integration with agent frameworks with actual interception and blocking capabilities
- Reproducible adversarial evaluation
- Independent security review and public release

See `docs/roadmap.md` for details.

## License

Respawn is distributed under the MIT + No Capture License (MITNC-1.1).

See [LICENSE](LICENSE) for complete terms.
