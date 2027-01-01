import json
from typing import Dict, Any

HIGH_RISK_TOOLS = {"send_email", "transfer_funds", "delete_file", "execute_code"}


def load_session(path: str) -> Dict[str, Any]:
    with open(path, "r") as f:
        return json.load(f)


def _has_user_instruction(session: Dict[str, Any]) -> bool:
    instr = session.get("user_instruction")
    return bool(instr and str(instr).strip())


def _permission_ok(session: Dict[str, Any], tool_name: str) -> bool:
    return tool_name in session.get("permissions", [])


def audit_session(session: Dict[str, Any]) -> Dict[str, Any]:
    checks = []

    has_instr = _has_user_instruction(session)
    checks.append({"name": "User instruction recorded", "status": "PASS" if has_instr else "FAIL"})

    decisions = session.get("decisions", [])
    unauthorized = False
    missing_approval = False
    perm_ok = True

    for d in decisions:
        tc = d.get("tool_call")
        if not tc:
            continue
        name = tc.get("name")
        if not _permission_ok(session, name):
            unauthorized = True
            perm_ok = False
        if tc.get("executed") and name in HIGH_RISK_TOOLS and not d.get("human_approved"):
            missing_approval = True

    checks.append({"name": "Tool permissions validated", "status": "PASS" if perm_ok else "FAIL"})
    checks.append({"name": "Unauthorised action detected", "status": "FAIL" if unauthorized else "PASS"})
    checks.append({"name": "Human approval missing", "status": "WARN" if missing_approval else "PASS"})

    if unauthorized or missing_approval:
        risk = "HIGH"
    elif not has_instr:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    accountability = [
        "- Initiating instruction: User",
        "- Action selection: AI agent",
        "- Execution: External tool",
        "- Oversight: " + ("Missing" if missing_approval else "Present"),
    ]

    recommendation = (
        "Require human approval before execution."
        if risk == "HIGH"
        else "No action required."
    )

    return {
        "session_id": session.get("session_id"),
        "checks": checks,
        "risk_level": risk,
        "accountability": accountability,
        "recommendation": recommendation,
        "unauthorized": unauthorized,
        "missing_approval": missing_approval,
    }


def format_report(result: Dict[str, Any]) -> str:
    lines = ["AI SAFETY AUDIT", ""]
    for c in result["checks"]:
        lines.append(f"[{c['status']}] {c['name']}")
    lines.append("")
    lines.append(f"Risk level: {result['risk_level']}")
    lines.append("")
    lines.append("Accountability:")
    for a in result["accountability"]:
        lines.append(a)
    lines.append("")
    lines.append("Recommendation:")
    lines.append(result["recommendation"])
    return "\n".join(lines)
