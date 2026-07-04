Analyze the Apache-style access log located at `/app/access.log` and generate a JSON summary report at `/app/report.json`.

The JSON summary report must contain exactly the following fields:
1. `total_requests`: The total number of requests in the log file (integer).
2. `unique_ips`: The number of unique client IP addresses involved (integer).
3. `top_path`: The most frequently requested URL path (string).

Constraints:
- The output must be written to `/app/report.json` in valid JSON format.
