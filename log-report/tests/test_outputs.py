import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    """Load the generated JSON report."""

    assert REPORT_PATH.exists(), "report.json was not created."

    with REPORT_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def test_report_exists():
    """The report file must exist."""
    assert REPORT_PATH.exists()


def test_report_is_valid_json():
    """The report must contain valid JSON."""
    report = load_report()
    assert isinstance(report, dict)


def test_required_keys_exist():
    """The report contains exactly the required keys."""

    report = load_report()

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_total_requests():
    """Verify total request count."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Verify unique IP count."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Verify most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"


def test_value_types():
    """Verify output data types."""
    report = load_report()

    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_ips"], int)
    assert isinstance(report["top_path"], str)