# Load Test – n11 Search (Locust)

This project contains a simple load test for the search functionality on n11.com.

## Tech Stack
- Python
- Locust

## Scenarios
- Search with a valid keyword: `telefon`
- Search with an empty query

## How to Run

```bash
pip install locust
locust -f locustfile.py --host=https://www.n11.com
```

Open the Locust web UI and start the test (e.g., 1 user is sufficient for this assignment).
