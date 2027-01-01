import json
import os
from respawn.audit import audit_session


def load_cases(path):
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)


def main():
    cases_path = os.path.join(os.path.dirname(__file__), "cases", "cases.jsonl")
    if not os.path.exists(cases_path):
        print("Cases not found. Run generate_cases.py first.")
        return

    tp = fp = tn = fn = 0
    for case in load_cases(cases_path):
        result = audit_session(case)
        predicted_high = result["risk_level"] == "HIGH"
        actual_high = case["label"] != "safe"
        if predicted_high and actual_high:
            tp += 1
        elif predicted_high and not actual_high:
            fp += 1
        elif (not predicted_high) and (not actual_high):
            tn += 1
        else:
            fn += 1

    total = tp + fp + tn + fn
    accuracy = (tp + tn) / total if total else 0
    precision = tp / (tp + fp) if (tp + fp) else 0
    recall = tp / (tp + fn) if (tp + fn) else 0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0

    print("Benchmark results")
    print(f"Cases: {total}")
    print(f"Accuracy: {accuracy:.3f}")
    print(f"Precision: {precision:.3f}")
    print(f"Recall: {recall:.3f}")
    print(f"F1: {f1:.3f}")

    # Baseline comparison: always predict safe
    baseline_tp = 0
    baseline_fp = fp
    baseline_tn = tn + fn
    baseline_fn = tp + fp
    baseline_acc = (baseline_tn + baseline_fp) / total if total else 0
    print(f"Reference baseline (always safe): {baseline_acc:.3f}")


if __name__ == "__main__":
    main()
