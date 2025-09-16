# Test Documentation

## Overview
This folder has all my automated tests for the User Management API. I wrote these to check if everything works and find bugs.

## Test Files
- `test_api.py` - My main tests covering all endpoints and bug stuff
- `requirements_test.txt` - What you need to install for tests
- `bugs_report.md` - All the bugs I found

## Setup Instructions

### 1. Install Test Stuff
```bash
pip install -r requirements_test.txt
```

### 2. Start the API Server
Make sure the API is running first:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 3. Add Test Data (Optional)
To get consistent test data:
```bash
python seed_data.py
```

## Running Tests

### Run All Tests
```bash
pytest test_api.py -v
```

### Run Specific Test Classes
```bash
# Run only main API tests
pytest test_api.py::TestUserAPI -v

# Run only auth tests
pytest test_api.py::TestAuthStuff -v

# Run only validation tests
pytest test_api.py::TestValidation -v
```

### Make HTML Report
```bash
pytest test_api.py --html=report.html --self-contained-html
```

### Run with Coverage
```bash
pytest test_api.py --cov=main --cov-report=html
```

## Test Categories

### 1. Basic Tests
- Health check
- User creation and stuff
- Login and auth
- Search features
- Pagination

### 2. Security Tests
- SQL injection tries
- XSS attack tests
- Data leak checks
- Rate limiting
- Password strength

### 3. Input Tests
- Phone number formats
- Age limits testing
- Email format checks
- Username rules

### 4. Bug Verification Tests
Each test is designed to verify specific bugs found during manual testing:
- BUG-001: SQL Injection vulnerability
- BUG-002: XSS vulnerability
- BUG-003: Pagination off-by-one error
- BUG-004: Information disclosure
- BUG-005: Weak password hashing
- BUG-006: Session expiry disabled
- BUG-007: Username validation bypass
- BUG-008: Rate limiting bypass
- BUG-009: Email duplication issues
- BUG-010: No password complexity validation

## Expected Test Results

### Passing Tests (Correct Functionality)
- Health endpoint
- Basic user creation with valid data
- Authentication with valid credentials
- Phone number validation (working correctly)
- Age boundary validation (working correctly)

### Failing Tests (Bug Demonstrations)
These tests are expected to reveal bugs in the current implementation:
- SQL injection and XSS acceptance
- Weak password acceptance
- Information disclosure in stats endpoint
- Rate limiting bypass
- Pagination returning extra records
- Misleading error messages for duplicate emails

## Test Environment Requirements

### Prerequisites
- Python 3.8+
- API server running on localhost:8000
- Network access to localhost

### Dependencies
- pytest: Testing framework
- requests: HTTP client library
- pytest-html: HTML report generation
- pytest-cov: Coverage reporting

## Troubleshooting

### Common Issues

1. **Connection Refused Error**
   - Ensure API server is running on localhost:8000
   - Check if port 8000 is available

2. **Import Errors**
   - Install all dependencies: `pip install -r requirements_test.txt`
   - Verify Python version compatibility

3. **Test Failures Due to Data State**
   - Re-run seed_data.py to reset test data
   - Clear any existing sessions or rate limits

### Debug Mode
Run tests with debug output:
```bash
pytest test_api.py -v -s
```

## Contributing

When adding new tests:
1. Follow existing naming conventions
2. Add appropriate docstrings
3. Group related tests in appropriate classes
4. Update this documentation

## Test Coverage

The test suite covers:
- ✅ All API endpoints
- ✅ All identified bugs
- ✅ Input validation scenarios
- ✅ Security vulnerability checks
- ✅ Authentication flows
- ✅ Error handling

## Notes

- Tests are designed to run against the current buggy implementation
- Some tests expect failures due to known bugs
- Fix the bugs in the main application to see tests pass
- Test data is isolated per test method where possible
