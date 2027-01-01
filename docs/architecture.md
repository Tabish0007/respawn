# Architecture

The framework treats an agent session as a structured log of externally observable events.

## Data flow

1. An agent (or wrapper) produces a session JSON file.
2. The CLI loads and validates the session.
3. The audit module applies policy checks.
4. The reporter renders a human-readable or JSON result.

## Core checks

- User instruction presence
- Permission coverage for each tool call
- Execution of unauthorised tools
- Missing human approval for high-risk tools

## Extension points

- Add new high-risk tools to `HIGH_RISK_TOOLS` in audit.py
- Add new checks by extending `audit_session`
- Custom reporters can consume the returned dict
