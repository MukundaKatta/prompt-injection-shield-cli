"""pis-scan: CLI wrapper around prompt-injection-shield-py.

Usage:
  pis-scan path/to/file.txt
  cat doc.md | pis-scan
  pis-scan --threshold 0.5 doc.md
  pis-scan --json doc.md
"""
import argparse
import dataclasses
import json
import sys

from prompt_injection_shield import scan


def main() -> int:
    p = argparse.ArgumentParser(description="Scan text for prompt-injection patterns.")
    p.add_argument("path", nargs="?", help="File to scan; reads stdin if omitted.")
    p.add_argument("--threshold", type=float, default=0.7, help="Minimum severity score to flag.")
    p.add_argument("--json", action="store_true", help="Emit JSON instead of human-readable output.")
    args = p.parse_args()

    text = sys.stdin.read() if args.path is None else open(args.path, encoding="utf-8").read()

    result = scan(text, threshold=args.threshold)

    if args.json:
        out = {
            "flagged": result.flagged,
            "score": result.score,
            "findings": [dataclasses.asdict(f) for f in result.findings],
        }
        print(json.dumps(out, indent=2))
        return 1 if result.flagged else 0

    if not result.flagged:
        print(f"clean (score={result.score:.2f})")
        return 0

    print(f"FLAGGED (score={result.score:.2f}, {len(result.findings)} finding(s))")
    for f in result.findings:
        print(f"  [{f.severity}] {f.rule}: {f.snippet[:80]}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
