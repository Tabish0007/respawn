import argparse
import json
import sys
from .audit import load_session, audit_session, format_report


def main():
    parser = argparse.ArgumentParser(prog="respawn")
    sub = parser.add_subparsers(dest="command", required=True)

    audit = sub.add_parser("audit", help="Audit an agent session JSON file")
    audit.add_argument("session", help="Path to agent session JSON")
    audit.add_argument("--json", action="store_true", help="Output JSON instead of text")

    args = parser.parse_args()

    if args.command == "audit":
        session = load_session(args.session)
        result = audit_session(session)
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print(format_report(result))
        sys.exit(0 if result["risk_level"] != "HIGH" else 1)


if __name__ == "__main__":
    main()
