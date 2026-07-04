import json
from pathlib import Path

def load_report():
    report_path = Path("/app/report.json")
    assert report_path.exists(), "no report.json found"
    with open(report_path) as f:
        return json.load(f)

def test_total_requests():
    """Verify success criterion 1: total_requests must be the total number of requests in the log file (6)."""
    data = load_report()
    assert "total_requests" in data, "total_requests key is missing"
    assert data["total_requests"] == 6, f"Expected 6 total requests, got {data['total_requests']}"

def test_unique_ips():
    """Verify success criterion 2: unique_ips must be the number of unique client IP addresses involved (3)."""
    data = load_report()
    assert "unique_ips" in data, "unique_ips key is missing"
    assert data["unique_ips"] == 3, f"Expected 3 unique IPs, got {data['unique_ips']}"

def test_top_path():
    """Verify success criterion 3: top_path must be the most frequently requested URL path ('/index.html')."""
    data = load_report()
    assert "top_path" in data, "top_path key is missing"
    assert data["top_path"] == "/index.html", f"Expected top_path to be '/index.html', got {data['top_path']}"
