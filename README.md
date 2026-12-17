# dependency-lens

A small command-line utility for finding risky version specifications before they reach CI.

Dependency Lens reads a `requirements.txt`-style file, classifies each dependency constraint, and produces a compact report for review. It is intentionally small, offline, and easy to drop into pre-commit hooks.

![Dependency Lens workflow](docs/workflow.png)

## What it checks

- dependencies without a version constraint
- wildcard versions
- broad minimum-only ranges
- exact pins suitable for reproducible builds

## Quick start

```bash
python -m pip install -e .
dependency-lens examples/requirements.txt
```

Example output:

```text
OK    httpx==0.27.2
REVIEW rich>=13
REVIEW pendulum
```

The command exits with status `1` when at least one dependency needs review, making it suitable for CI.

## Development

```bash
python -m pip install -e ".[test]"
pytest
```

## Project layout

- `src/dependency_lens/` - parser and CLI
- `tests/` - unit tests
- `examples/` - sample input
- `docs/` - workflow notes

## License

MIT
