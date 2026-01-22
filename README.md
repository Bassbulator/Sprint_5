# Sprint_5
## Project Description

Sprint_5 is an automated testing suite for a web marketplace application built with Selenium and pytest. The project focuses on testing critical user workflows including:

- **User Authentication**: Login and logout functionality
- **User Registration**: New user account creation with validation
- **Email Validation**: Incorrect email format detection
- **Ad Management**: Posting and managing classified advertisements

The tests are designed to verify both positive scenarios (successful operations) and negative scenarios (error handling, validation).

### Project Components

- **conftest.py**: Pytest fixtures for WebDriver initialization and test data generation
- **locators.py**: Selenium locators organized by page and functionality using Page Object Model pattern
- **pytest.ini**: Pytest configuration
- **tests/**: Test modules for different features

## Running Tests

### Prerequisites
- Python 3.x
- Chrome browser with ChromeDriver
- Selenium
- pytest

### Installation
```bash
pip install selenium pytest
```

### Commands to Run Tests

Run all tests:
```bash
pytest
```

Run tests with verbose output:
```bash
pytest -v
```

Run tests with detailed output showing print statements:
```bash
pytest -v -s
```

Run specific test file:
```bash
pytest tests/test_login.py
```

Run specific test by name:
```bash
pytest tests/test_login.py::test_login_success
```

Run tests matching a pattern:
```bash
pytest -k "login"
```

Run tests with a specific marker (if configured):
```bash
pytest -m marker_name
```

Generate an HTML report:
```bash
pytest --html=report.html --self-contained-html
```

Run tests with timeout (stops if test takes too long):
```bash
pytest --timeout=300
```

Stop on first failure:
```bash
pytest -x
```

Show the last N lines of output before a failure:
```bash
pytest -vv --tb=short
```