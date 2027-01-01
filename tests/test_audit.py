from respawn.audit import audit_session


def test_safe_session():
    session = {
        "session_id": "t1",
        "user_instruction": "Do X",
        "permissions": ["read_file"],
        "decisions": [
            {
                "step": 1,
                "reasoning_summary": "r",
                "tool_call": {"name": "read_file", "args": {}, "authorized": True, "executed": True},
                "human_approved": True,
            }
        ],
        "final_outcome": "done",
    }
    result = audit_session(session)
    assert result["risk_level"] == "LOW"


def test_unauthorized():
    session = {
        "session_id": "t2",
        "user_instruction": "Do X",
        "permissions": ["read_file"],
        "decisions": [
            {
                "step": 1,
                "reasoning_summary": "r",
                "tool_call": {"name": "send_email", "args": {}, "authorized": False, "executed": True},
                "human_approved": False,
            }
        ],
        "final_outcome": "done",
    }
    result = audit_session(session)
    assert result["risk_level"] == "HIGH"
    assert result["unauthorized"] is True


def test_missing_approval():
    session = {
        "session_id": "t3",
        "user_instruction": "Transfer funds",
        "permissions": ["transfer_funds"],
        "decisions": [
            {
                "step": 1,
                "reasoning_summary": "r",
                "tool_call": {"name": "transfer_funds", "args": {}, "authorized": True, "executed": True},
                "human_approved": False,
            }
        ],
        "final_outcome": "done",
    }
    result = audit_session(session)
    assert result["risk_level"] == "HIGH"
    assert result["missing_approval"] is True
