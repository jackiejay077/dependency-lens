"""Rules for classifying dependency specifications."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Finding:
    requirement: str
    status: str
    reason: str


def inspect_requirement(line: str) -> Finding | None:
    requirement = line.strip()
    if not requirement or requirement.startswith("#"):
        return None

    if "==" in requirement and "*" not in requirement:
        return Finding(requirement, "OK", "exactly pinned")

    if "*" in requirement:
        return Finding(requirement, "REVIEW", "wildcard version")

    if any(operator in requirement for operator in (">=", "<=", "~=", ">", "<")):
        return Finding(requirement, "REVIEW", "version range")

    return Finding(requirement, "REVIEW", "no version constraint")


def inspect_file(path: str | Path) -> list[Finding]:
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return [
        finding
        for line in lines
        if (finding := inspect_requirement(line)) is not None
    ]
