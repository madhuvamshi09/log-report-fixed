Read the Apache access log located at /app/access.log.

Write a JSON report to /app/report.json.

The JSON file must contain exactly these fields:

{
  "total_requests": <integer>,
  "unique_ips": <integer>,
  "top_path": "<string>"}

Success criteria:

1. Read the log from /app/access.log.
2. Count the total number of requests.
3. Count the number of unique client IP addresses.
4. Determine the most frequently requested request path and store it in "top_path".
5. Write the results as valid JSON to /app/report.json.

Do not modify the input log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.