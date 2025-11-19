# Petstore CRUD API Tests

This project contains automated API tests for the Petstore Swagger `/pet` endpoints.

## Tech Stack
- Python
- Pytest
- Requests

## Scenarios
- Create pet (POST)
- Get pet (GET)
- Update pet (PUT)
- Delete pet (DELETE)
- Negative scenario: Get deleted/non-existing pet (expect 404)

## How to Run

```bash
pip install pytest requests
pytest -v
```
