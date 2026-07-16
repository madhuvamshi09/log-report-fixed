import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    """Load the generated JSON report."""
    assert REPORT_PATH.is_file(), "Missing /app/report.json"

    try:
        report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc

    assert isinstance(report, dict), "report.json must contain a JSON object"
    return report


def test_success_criterion_1_schema():
    """Success criterion 1: report.json contains exactly the required fields and types."""
    report = load_report()

    assert set(report) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }

    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_ips"], int)
    assert isinstance(report["top_path"], str)


def test_success_criterion_2_total_requests():
    """Success criterion 2: total_requests equals 6."""
    report = load_report()
    assert report["total_requests"] == 6


def test_success_criterion_3_unique_ips():
    """Success criterion 3: unique_ips equals 3."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_success_criterion_4_top_path():
    """Success criterion 4: top_path is /index.html."""
    report = load_report()
    assert report["top_path"] == "/index.html"


def test_success_criterion_5_output_file():
    """Success criterion 5: the report is written to /app/report.json."""
    assert REPORT_PATH.is_file()