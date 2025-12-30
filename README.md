# Roman Numeral Service (Base)
HTTP service that converts integers into Roman numerals.
Implemented as a production-style backend API with validation, testing, and extensibility.

## Roman Numeral Specification
Roman numeral rules are based on the standard specification described on Wikipedia:
https://en.wikipedia.org/wiki/Roman_numerals

## Endpoint
#### Single conversion

GET http://localhost:8080/romannumeral?query={integer}

- parameter `query` must be an integer in the range 1-255.

## Success response (JSON)
```json
{ "input": "1", "output": "I" }
```
Error responses:
- Errors are returned as plain text with HTTP status code 400

## Extensions

### Extension 1
- Expanded supported input range to 1–3999.

### Extension 2

GET http://localhost:8080/romannumeral?min={integer}&max={integer}

- Both min and max must be provided
- min must be less than max
- Values must be in the range 1–3999

## Success response (JSON)
```json
{
  "conversions": [
    {"input": "1", "output": "I"},
    {"input": "2", "output": "II"},
    {"input": "3", "output": "III"}
  ]
}
```
Results are in ascending order.

## Build and Run
### Local/Dev
```commandline
python -m venv venv
# Windows PowerShell: .\venv\Scripts\Activate.ps1
# Git Bash: source venv/Scripts/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload
```

### Extension 3
### With docker (containerized)
```commandline
docker build -t romannumeral-service .
docker run --rm -p 8080:8080 romannumeral-service
```
### Example requests
```commandline
curl "http://localhost:8080/romannumeral?query=52"
curl "http://localhost:8080/romannumeral?min=1&max=3"
```

## Run tests
```commandline
pytest -q
pytest tests/test_single.py -v (for base/extension 1)
pytest tests/test_range.py -v (for extension 2)
```

## Engineering & Testing Methodology
- Built incrementally: base endpoint → extended range → parallel range queries
- Strict input validation with clear error responses
- Roman numeral conversion implemented manually without external libraries
- Unit tests cover valid inputs, edge cases, and invalid scenarios
- Parallel computation is used for range queries while preserving output order
- Service is containerized with Docker for reproducible builds and execution

## Project Structure
```commandline
app/                - FastAPI application and business logic
tests/              - Pytest test cases
Dockerfile          - Docker image definition for the service
.dockerignore       - Files exclduded from docker build
README.md           - Project documentation
requirements.txt    - Dependency list
pytest.ini          - Pytest configuration
```

## Dependencies
- fastapi – HTTP API framework
- uvicorn – ASGI server
- pytest – Test framework
- httpx – Required by FastAPI TestClient

## Extensions Implemented

#### Extension 1
- Expanded supported input range from 1–255 to 1–3999

#### Extension 2
- Added range query support using min and max
- Values are converted in parallel
- Results are returned in ascending order

#### Extension 3
- Containerized the service using Docker for reproducible builds and execution
- Added `Dockerfile` and `.dockerignore` for production-style packaging
- Enabled running the API without local Python environment setup