# Python Example Application

Sample Python application with unit tests for CI/CD pipeline validation.

## Running the Application

```bash
python sample.py
```

## Running Unit Tests

```bash
python -m pytest -v
```

## Running with Coverage

```bash
python -m pytest --cov=. --cov-report=term-missing -v
```

## Test Files

| File | Tests | Description |
|------|-------|-------------|
| `sample_test.py` | 5 | Basic arithmetic operations |
| `test_string_utils.py` | 12 | Palindrome checks, word counting |
| `test_math_advanced.py` | 22 | Factorial, prime numbers, Fibonacci |
| `test_conversions.py` | 17 | Temperature conversion, list flattening |
