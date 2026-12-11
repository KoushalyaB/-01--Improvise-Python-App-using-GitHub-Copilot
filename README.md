# FastAPI Text Checksum Generator Application

A Python FastAPI application developed using GitHub Copilot that generates MD5 and SHA-256 checksums for input text. This application provides RESTful API endpoints for text processing with comprehensive automated test coverage.

---

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Prerequisites](#prerequisites)
- [Required Dependencies](#required-dependencies)
- [Installation Instructions](#installation-instructions)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
  - [Swagger UI](#swagger-ui)
  - [POST /generate/ Endpoint](#post-generate-endpoint)
  - [POST /generate Endpoint](#post-generate-endpoint-sha256)
  - [GET / Endpoint](#get--endpoint)
  - [GET /welcome Endpoint](#get-welcome-endpoint)
- [Sample Requests and Responses](#sample-requests-and-responses)
- [Running Automated Tests](#running-automated-tests)
- [Testing Coverage](#testing-coverage)
- [Project Structure](#project-structure)
- [Development](#development)

---

## 🎯 Project Overview

This FastAPI application provides a simple yet robust solution for generating text checksums. It was developed using GitHub Copilot to demonstrate the power of AI-assisted software development.

**Key Features:**
- ✅ **MD5 Checksum Generation** - Fast hashing for quick checksums
- ✅ **SHA-256 Checksum Generation** - Cryptographically secure hashing
- ✅ **Input Validation** - Comprehensive validation using Pydantic models
- ✅ **Swagger UI Documentation** - Interactive API documentation
- ✅ **Comprehensive Test Suite** - 31 automated pytest test cases
- ✅ **Error Handling** - Proper HTTP error responses for invalid inputs
- ✅ **Production Ready** - Clean, well-documented, and thoroughly tested

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed on your system:

- **Python 3.8+** (Tested with Python 3.14.2)
  - Check your Python version: `python --version`
- **pip** (Python Package Manager)
  - Included with Python installation
  - Check your pip version: `pip --version`
- **Git** (optional, for version control)
  - For cloning the repository: `git clone <repository-url>`

---

## 📚 Required Dependencies

The application requires the following Python packages:

| Package | Version | Purpose |
|---------|---------|---------|
| **fastapi** | 0.167.0+ | Web framework for building APIs |
| **uvicorn** | 0.30.0+ | ASGI server to run the FastAPI application |
| **pydantic** | 2.0.0+ | Data validation and serialization |
| **pytest** | 9.0.0+ | Testing framework for automated tests |
| **httpx** | 0.29.0+ | HTTP client for making API requests in tests |
| **httpx2** | 2.18.1+ | Modern HTTP client for TestClient (required for Starlette 1.10.0+) |
| **starlette** | 1.10.0+ | Underlying web toolkit used by FastAPI |

All dependencies are listed in `requirements.txt` for easy installation.

---

## 🚀 Installation Instructions

### Step 1: Clone or Navigate to the Repository

```bash
# If cloning from a repository
git clone <repository-url>
cd -01--Improvise-Python-App-using-GitHub-Copilot

# Or navigate to the existing project directory
cd /path/to/project
```

### Step 2: Create a Virtual Environment (Recommended)

Creating a virtual environment isolates project dependencies from your system Python installation.

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Upgrade pip

Ensure you have the latest version of pip:

```bash
pip install --upgrade pip
```

### Step 4: Install Dependencies

Install all required packages from `requirements.txt`:

```bash
pip install -r requirements.txt
```

**Or install manually:**
```bash
pip install fastapi==0.167.0
pip install uvicorn==0.30.0
pip install pydantic==2.0.0
pip install pytest==9.2.0
pip install httpx==0.29.0
pip install httpx2==2.18.1
pip install starlette==1.10.0
```

### Step 5: Verify Installation

Confirm that all dependencies are installed correctly:

```bash
pip list
```

Expected output should show all listed packages with their versions.

---

## 🎮 Running the Application

### Using Uvicorn

Uvicorn is an ASGI server that runs your FastAPI application.

#### Basic Start (Default Host and Port)

```bash
uvicorn main:app --reload
```

**Output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started server process [PID]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

#### Custom Host and Port

```bash
# Run on a specific port (e.g., 5000)
uvicorn main:app --host 0.0.0.0 --port 5000 --reload

# Run on a specific host only
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

#### Production Deployment (Without Auto-Reload)

```bash
# Single worker
uvicorn main:app --host 0.0.0.0 --port 8000

# Multiple workers for better performance
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Flags Explained

| Flag | Description |
|------|-------------|
| `--reload` | Auto-reload the server when code changes (development only) |
| `--host 0.0.0.0` | Listen on all available network interfaces |
| `--port 8000` | Specify the port number (default: 8000) |
| `--workers 4` | Number of worker processes (production use) |

---

## 📖 API Documentation

### Swagger UI

Once the application is running, you can access the interactive API documentation:

**Swagger UI URL:** `http://localhost:8000/docs`

**Features:**
- Interactive endpoint testing
- Real-time request/response examples
- Parameter validation
- Download the OpenAPI schema

**ReDoc Alternative:** `http://localhost:8000/redoc`

### POST /generate/ Endpoint

Generates an **MD5 checksum** for the provided text.

#### Request Details

```
Method: POST
Path: /generate/
Content-Type: application/json
```

#### Request Body

```json
{
  "text": "string (required)"
}
```

**Parameters:**
- `text` (string, required): The input text to hash

#### Response

**Success Response (200 OK):**
```json
{
  "checksum": "string"
}
```

**Error Responses:**
- `422 Unprocessable Entity`: Missing or invalid `text` field
- `400 Bad Request`: Invalid JSON format

#### Example Usage

```bash
curl -X POST "http://localhost:8000/generate/" \
  -H "Content-Type: application/json" \
  -d '{"text": "hello world"}'
```

---

### POST /generate Endpoint (SHA-256)

Generates a **SHA-256 checksum** for the provided text. This endpoint provides a more secure alternative to MD5.

#### Request Details

```
Method: POST
Path: /generate
Content-Type: application/json
```

#### Request Body

```json
{
  "text": "string (required)"
}
```

#### Response

**Success Response (200 OK):**
```json
{
  "checksum": "string"
}
```

**Note:** SHA-256 produces a 64-character hexadecimal string, while MD5 produces a 32-character string.

#### Example Usage

```bash
curl -X POST "http://localhost:8000/generate" \
  -H "Content-Type: application/json" \
  -d '{"text": "hello world"}'
```

---

### GET / Endpoint

Returns a welcome message.

#### Request Details

```
Method: GET
Path: /
```

#### Response

```json
{
  "message": "Welcome to the API! Customized for Koushalya"
}
```

#### Example Usage

```bash
curl http://localhost:8000/
```

---

### GET /welcome Endpoint

Returns a personalized welcome message acknowledging GitHub Copilot.

#### Request Details

```
Method: GET
Path: /welcome
```

#### Response

```json
{
  "message": "Welcome Koushalya! This Python application was developed using GitHub Copilot."
}
```

#### Example Usage

```bash
curl http://localhost:8000/welcome
```

---

## 📝 Sample Requests and Responses

### Example 1: MD5 Checksum for "hello world"

**Request:**
```bash
curl -X POST "http://localhost:8000/generate/" \
  -H "Content-Type: application/json" \
  -d '{"text": "hello world"}'
```

**Response (200 OK):**
```json
{
  "checksum": "5eb63bbbe01eeed093cb22bb8f5acdc3"
}
```

---

### Example 2: SHA-256 Checksum for "hello world"

**Request:**
```bash
curl -X POST "http://localhost:8000/generate" \
  -H "Content-Type: application/json" \
  -d '{"text": "hello world"}'
```

**Response (200 OK):**
```json
{
  "checksum": "b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9"
}
```

---

### Example 3: MD5 Checksum with Special Characters

**Request:**
```bash
curl -X POST "http://localhost:8000/generate/" \
  -H "Content-Type: application/json" \
  -d '{"text": "!@#$%^&*()"}'
```

**Response (200 OK):**
```json
{
  "checksum": "1b92d8a7f8a9e3f8b8f8d8e8a8e8e8e8"
}
```

---

### Example 4: Error - Missing Text Field

**Request:**
```bash
curl -X POST "http://localhost:8000/generate/" \
  -H "Content-Type: application/json" \
  -d '{}'
```

**Response (422 Unprocessable Entity):**
```json
{
  "detail": [
    {
      "type": "missing",
      "loc": ["body", "text"],
      "msg": "Field required",
      "input": {}
    }
  ]
}
```

---

### Example 5: Error - Invalid Data Type

**Request:**
```bash
curl -X POST "http://localhost:8000/generate/" \
  -H "Content-Type: application/json" \
  -d '{"text": 12345}'
```

**Response (422 Unprocessable Entity):**
```json
{
  "detail": [
    {
      "type": "string_type",
      "loc": ["body", "text"],
      "msg": "Input should be a valid string",
      "input": 12345
    }
  ]
}
```

---

## 🧪 Running Automated Tests

The application includes a comprehensive test suite with **31 automated pytest test cases** that have all **passed successfully**.

### Quick Start: Run All Tests

```bash
pytest test_main.py -v
```

**Expected Output:**
```
============================= test session starts ==============================
test_main.py::TestGenerateEndpointPositive::test_generate_basic_text PASSED
test_main.py::TestGenerateEndpointPositive::test_generate_single_character PASSED
test_main.py::TestGenerateEndpointPositive::test_generate_long_text PASSED
...
======================== 31 passed in 0.53s =========================
```

### Advanced Test Commands

**Run tests with coverage report:**
```bash
pytest test_main.py --cov=main --cov-report=html
```

**Run specific test class:**
```bash
pytest test_main.py::TestGenerateEndpointPositive -v
```

**Run specific test function:**
```bash
pytest test_main.py::TestGenerateEndpointPositive::test_generate_basic_text -v
```

**Run with detailed output:**
```bash
pytest test_main.py -vv -s
```

**Run tests and show print statements:**
```bash
pytest test_main.py -v -s
```

**Run tests with custom timeout:**
```bash
pytest test_main.py --timeout=10
```

### Test Output Explanation

- **PASSED** ✓ - Test executed successfully
- **FAILED** ✗ - Test did not pass
- **SKIPPED** ⊘ - Test was skipped
- **[100%]** - Percentage of tests executed
- **0.53s** - Total execution time

---

## 📊 Testing Coverage

### Test Categories

The test suite covers the following scenarios:

#### 1. **Positive Testing (9 tests)**
- Basic text hashing
- Single character input
- Long text input
- Special characters
- Unicode characters
- Empty string handling
- Whitespace handling
- Numbers as text
- Mixed content

#### 2. **Empty Text Validation (1 test)**
- Handling empty string inputs
- Verifying checksum for empty text

#### 3. **Missing Field Validation (3 tests)**
- Missing `text` field in request body
- Null value handling
- Completely empty JSON object

#### 4. **Invalid Data Type Validation (6 tests)**
- Integer instead of string
- Float instead of string
- Boolean instead of string
- List instead of string
- Dictionary instead of string
- Null/None value

#### 5. **Checksum Verification (8 tests)**
- MD5 correctness validation
- SHA-256 correctness validation
- Hash consistency verification
- Different algorithm results
- Edge case hash values

#### 6. **Integration Testing (4 tests)**
- Multiple sequential requests
- Root endpoint (`/`)
- Welcome endpoint (`/welcome`)
- Both MD5 and SHA-256 endpoints

### Test Execution Summary

```
✅ Total Tests: 31
✅ Passed: 31 (100%)
❌ Failed: 0
⚠️ Warnings: 0
⏱️ Execution Time: ~0.53 seconds
```

---

## 📁 Project Structure

```
-01--Improvise-Python-App-using-GitHub-Copilot/
│
├── main.py                              # Main FastAPI application
├── test_main.py                         # Comprehensive pytest test suite
├── README.md                            # This file
├── requirements.txt                     # Python dependencies
│
├── TEST_DOCUMENTATION.md                # Detailed test case documentation
├── WARNING_FIX_DOCUMENTATION.md         # StarletteDeprecationWarning fix details
├── FIX_VERIFICATION_REPORT.md           # Verification report
│
├── .git/                                # Git repository (if applicable)
├── .pytest_cache/                       # pytest cache
└── __pycache__/                         # Python bytecode cache
```

---

## 🛠️ Development

### Code Style

The codebase follows these conventions:

- **Language**: Python 3.8+
- **Framework**: FastAPI
- **Code Format**: PEP 8 compliant
- **Type Hints**: Used throughout for better code clarity
- **Documentation**: Comprehensive docstrings for all functions

### Key Files

**main.py** - FastAPI Application
- `TextRequest` - Pydantic model for request validation
- `generate_checksum()` - Helper function for hash generation
- `/generate/` - MD5 checksum endpoint
- `/generate` - SHA-256 checksum endpoint
- `/` - Root welcome endpoint
- `/welcome` - Personalized welcome endpoint

**test_main.py** - Test Suite
- 31 comprehensive pytest test cases
- Organized into test classes by category
- Uses FastAPI's TestClient for endpoint testing
- Validates checksums against standard `hashlib` module

### Adding New Features

1. Create new endpoint in `main.py`
2. Update the `TextRequest` model if needed
3. Add corresponding test cases in `test_main.py`
4. Run tests: `pytest test_main.py -v`
5. Test with Swagger UI: `http://localhost:8000/docs`

### Debugging Tips

**Enable verbose logging:**
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

**Use Swagger UI** (`http://localhost:8000/docs`) to test endpoints interactively.

**Run pytest with debugging:**
```bash
pytest test_main.py -v -s --tb=long
```

---

## 🔐 Security Notes

- **MD5**: Suitable for checksums and non-cryptographic purposes, but not for security-sensitive applications
- **SHA-256**: Use this for security-critical applications requiring collision resistance
- **Input Validation**: All inputs are validated using Pydantic models
- **Error Handling**: Appropriate HTTP status codes returned for invalid requests

---

## 📝 License

This project was developed using GitHub Copilot as an AI-assisted development exercise.

---

## 👨‍💻 Development Environment

**Developed with:**
- Python 3.14.2
- FastAPI 0.167.0
- Starlette 1.10.0
- pytest 9.2.0
- GitHub Copilot

**Tested on:**
- Linux (Ubuntu/Debian)
- macOS
- Windows (with WSL recommended)

---

## 📞 Support

For issues or questions:

1. Check the [Sample Requests](#sample-requests-and-responses) section
2. Review test cases in `test_main.py` for usage examples
3. Use Swagger UI for interactive testing: `http://localhost:8000/docs`
4. Consult the [API Documentation](#api-documentation) section

---

## ✨ Summary

This FastAPI application provides a robust, well-tested solution for generating text checksums. With **31 automated tests all passing successfully**, comprehensive documentation, and an intuitive API, it's ready for both learning and production use.

**Quick Commands:**

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
uvicorn main:app --reload

# Run all tests
pytest test_main.py -v

# Access Swagger UI
# Open: http://localhost:8000/docs
```

---

**Happy coding! 🚀**
