from dependency_lens.core import inspect_requirement


def test_exact_pin_is_ok():
    finding = inspect_requirement("httpx==0.27.2")
    assert finding is not None
    assert finding.status == "OK"


def test_range_needs_review():
    finding = inspect_requirement("rich>=13")
    assert finding is not None
    assert finding.status == "REVIEW"
    assert finding.reason == "version range"


def test_unconstrained_dependency_needs_review():
    finding = inspect_requirement("pendulum")
    assert finding is not None
    assert finding.reason == "no version constraint"


def test_comments_are_ignored():
    assert inspect_requirement("# local tooling") is None
