"""Quant-Grade / Whale Intelligence | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path


def evaluate(blocks):
    # The expected window starts immediately after anchor K.
    parent, expected = "K", {101: "L", 102: "M", 103: "N"}
    heights = {b[0] for b in blocks}
    rows = [("Heights present", f"{len(heights & expected.keys())} / 3", heights == set(expected))]
    count = 0
    for height, identity in expected.items():
        found = [b for b in blocks if b[0] == height]
        if len(found) != 1:
            fault = "Ambiguous" if found else "Missing"
            rows.append((f"Block {height}", fault, False))
            return "Repair window", rows
        _, block, previous, logs = found[0]
        if block != identity or previous != parent:
            rows.append((f"Block {height}", f"{previous} to {block}", False))
            return "Branch mismatch", rows
        if logs is None:
            rows.append((f"Block {height}", "Log receipt missing", False))
            return "Read logs", rows
        positions = set(logs)
        count += len(positions)
        rows.append((f"Block {height}", f"{block} / {len(positions)} logs", True))
        parent = block
    if heights != set(expected):
        return "Check range", rows
    return f"{count} distinct logs", rows


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
