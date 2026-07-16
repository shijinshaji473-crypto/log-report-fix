There's an Apache-style access log at /app/access.log. Parse it and write a summary
report to /app/report.json.

The report must be a JSON object with exactly these keys:
- total_requests: integer, the total number of log lines in the file
- unique_ips: integer, the number of distinct client IP addresses (the first field
  of each log line)
- top_path: string, the request path (e.g. "/index.html") that appears most often
  across all HTTP methods, parsed from the quoted request line (e.g. from
  "GET /index.html HTTP/1.1" the path is /index.html)

Success criteria:
1. /app/report.json exists and contains valid JSON.
2. total_requests equals the number of non-empty lines in /app/access.log.
3. unique_ips equals the number of distinct IP addresses found in the log.
4. top_path equals the most frequently requested path in the log.