"""Command-line interface for Dependency Lens."""

from __future__ import annotations

import argparse

from .core import inspect_file


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dependency-lens",
        description="Find dependency specifications that deserve review.",
    )
    parser.add_argument("requirements", help="Path to a requirements.txt-style file")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    findings = inspect_file(args.requirements)

    for finding in findings:
        print(f"{finding.status:<7}{finding.requirement}  ({finding.reason})")

    review_count = sum(item.status == "REVIEW" for item in findings)
    print(f"\n{len(findings)} checked; {review_count} need review")
    return 1 if review_count else 0


if __name__ == "__main__":
    raise SystemExit(main())
