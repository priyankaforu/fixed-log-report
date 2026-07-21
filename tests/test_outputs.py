import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Values derived independently from the fixed input log at /app/access.log:
#   6 non-empty lines
#   3 distinct client IPs (192.168.0.1, 192.168.0.2, 10.0.0.5)
#   /index.html requested 3 times vs /about.html 2 and /api/login 1
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def load_report():
    return json.loads(REPORT.read_text())


def test_report_is_json_object():
    """Criterion 1: /app/report.json exists and parses as a JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    assert isinstance(load_report(), dict), "report.json is not a JSON object"


def test_report_has_exactly_three_keys():
    """Criterion 2: the object has exactly the three required keys."""
    assert set(load_report()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Criterion 3: total_requests equals the number of non-empty log lines."""
    value = load_report()["total_requests"]
    assert isinstance(value, int), "total_requests is not an integer"
    assert value == EXPECTED_TOTAL_REQUESTS


def test_unique_ips():
    """Criterion 4: unique_ips equals the number of distinct client IPs."""
    value = load_report()["unique_ips"]
    assert isinstance(value, int), "unique_ips is not an integer"
    assert value == EXPECTED_UNIQUE_IPS


def test_top_path():
    """Criterion 5: top_path is the most frequently requested path."""
    value = load_report()["top_path"]
    assert isinstance(value, str), "top_path is not a string"
    assert value == EXPECTED_TOP_PATH
