An Apache-style access log is available at `/app/access.log`.

Read the log file and generate a JSON report at `/app/report.json`.

Your solution must:

1. Read the input log from `/app/access.log`.
2. Count the total number of requests.
3. Count the number of unique client IP addresses.
4. Determine the most frequently requested path.
5. Write a valid JSON object to `/app/report.json`.

The output file must contain exactly these keys:

```json
{
  "total_requests": <integer>,
  "unique_ips": <integer>,
  "top_path": "<string>"
}
```

Do not create any additional output files.