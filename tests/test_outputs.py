import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _expected():
    """Independently recompute the expected report straight from the log file."""
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def _load_report():
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_exists_and_valid_json():
    """Success criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    _load_report()


def test_total_requests():
    """Success criterion 2: total_requests equals the number of log lines."""
    report = _load_report()
    expected = _expected()
    assert report.get("total_requests") == expected["total_requests"], (
        f"expected total_requests={expected['total_requests']}, "
        f"got {report.get('total_requests')}"
    )


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IPs."""
    report = _load_report()
    expected = _expected()
    assert report.get("unique_ips") == expected["unique_ips"], (
        f"expected unique_ips={expected['unique_ips']}, got {report.get('unique_ips')}"
    )


def test_top_path():
    """Success criterion 4: top_path equals the most frequently requested path."""
    report = _load_report()
    expected = _expected()
    assert report.get("top_path") == expected["top_path"], (
        f"expected top_path={expected['top_path']!r}, got {report.get('top_path')!r}"
    )