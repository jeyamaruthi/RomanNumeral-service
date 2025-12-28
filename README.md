# Roman Numeral Service (Base)

## Endpoint
GET http://localhost:8080/romannumeral?query={integer}

- parameter `query` must be an integer in the range 1-255.

## Success response (JSON)
```json
{ "input": "1", "output": "I" }
