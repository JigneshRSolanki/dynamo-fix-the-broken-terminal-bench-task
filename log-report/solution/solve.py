import json
import re
from collections import Counter

ACCESS_LOG = "/app/access.log"
OUTPUT_FILE = "/app/report.json"

paths = Counter()
ips = set()
total_requests = 0

with open(ACCESS_LOG, encoding="utf-8") as log_file:
    for line in log_file:
        line = line.strip()

        if not line:
            continue

        total_requests += 1

        parts = line.split()

        if parts:
            ips.add(parts[0])

        match = re.search(r'"[A-Z]+ (\S+) ', line)

        if match:
            paths[match.group(1)] += 1

report = {
    "total_requests": total_requests,
    "unique_ips": len(ips),
    "top_path": paths.most_common(1)[0][0] if paths else "",
}

with open(OUTPUT_FILE, "w", encoding="utf-8") as output_file:
    json.dump(report, output_file, indent=2)

print(f"Report written to {OUTPUT_FILE}")