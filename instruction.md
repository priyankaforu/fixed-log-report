An Apache-style access log is at /app/access.log. Parse it and write a JSON summary
report to /app/report.json.

The report must be a single JSON object with exactly these three keys:

- "total_requests" — integer
- "unique_ips" — integer
- "top_path" — string

Success criteria:

1. /app/report.json exists and parses as a JSON object.
2. The object has exactly the three keys "total_requests", "unique_ips", and "top_path" — no more, no fewer.
3. "total_requests" is an integer equal to the number of non-empty lines in the log.
4. "unique_ips" is an integer equal to the number of distinct client IP addresses, where the client IP is the first whitespace-separated field on each line.
5. "top_path" is a string equal to the most frequently requested path, taken from the quoted request line (the portion between the HTTP method and the protocol version).
