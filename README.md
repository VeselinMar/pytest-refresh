## 🗂️ Configuration

Pytest provides two powerful configuration mechanisms that help you organize fixtures, settings, and reusable test logic:  
**`conftest.py`** and **`pytest.ini`**.  
They allow you to keep your test suite clean, modular, and scalable.

---

## 📌 `conftest.py` — Shared Fixtures & Test Utilities

`conftest.py` is a special file recognized automatically by pytest.  
Any fixtures or hooks defined inside it become available **to all tests within that directory and its subdirectories**.

### ✅ What `conftest.py` Is Used For

- Defining **fixtures** shared across multiple test files  
- Creating reusable **setup/teardown logic**  
- Implementing pytest **hooks** (e.g., logging, environment setup)  
- Reducing duplication across test modules  
- Keeping test files lightweight and focused on test logic  

### 📄 Example `conftest.py`

```python
import pytest
from stuff.accum import Accumulator

@pytest.fixture
def accum():
    """Provides a fresh Accumulator instance for each test."""
    return Accumulator()
```
Now all tests in the same directory tree can simply request accum:
```python
def test_initial_count(accum):
    assert accum.count == 0
```
### 🔍 Key Notes About conftest.py
- No need to import it — pytest loads it automatically
- Multiple conftest.py files can exist at different folder levels
- Scopes apply normally (function, module, session, etc.)
- Great for organizing fixtures per test category (API, UI, DB, etc.)

## ⚙️ pytest.ini — Central Pytest Configuration
Lets you define:
- Markers
- Test paths
- Console output options
- Add default CLI options
- Playwright/xdist configuration
- Ignore rules

### 📄 Example pytest.ini
```ini
[pytest]
markers = 
    accumulator
    math
    ui
    api
testpaths = tests
addopts = 
    --disable-warnings
    --maxfail=1
```

### markers
Define custom markers so you can run tests selectively:
```bash
python3 -m pytest -m "ui"
```
Markers must be registered in pytest.ini to avoid warnings.

### testpaths
Tells pytest where to look for tests:
```bash
testpaths = tests
```
### addopts
Add default command-line options for every test run.
```ini
addopts =
    --disable-warnings
    --cov=stuff
    --cov-report=html
```
## 🔁 Parametrization in Pytest

**Parametrization** is a pytest feature that lets you run the same test function multiple times with different inputs.  
Instead of writing several nearly identical tests, you write **one** test and supply all input variations to it.

---

## ✅ Why Use Parametrization?

- Avoids repetitive test functions  
- Makes test intent clearer  
- Ensures broad input coverage  
- Ideal for testing equivalence classes  
- Keeps the test suite clean and maintainable  

---

## 🛠 How Parametrization Works

The `@pytest.mark.parametrize` decorator takes:

1. **A comma-separated string** listing the argument names  
2. **A list of tuples**, where each tuple provides values for those arguments  

Example:

```python
@pytest.mark.parametrize("x, y, expected", [
    (1, 2, 3),
    (5, -1, 4),
    (10, 0, 10),
])
def test_addition(x, y, expected):
    assert x + y == expected
```

## 🧩 Fixtures in Pytest

**Fixtures** are one of pytest’s most powerful features.  
They allow you to **create reusable test setup code** that can be shared across multiple tests.

---

## ✅ Why Use Fixtures?

- Avoid repetitive setup code  
- Make tests cleaner and more readable  
- Provide isolated, fresh objects for each test  
- Allow modular, composable setup logic  
- Support setup/teardown automatically  

---

## 🛠 How Fixtures Work

A fixture is a function decorated with `@pytest.fixture`.

Example:

```python
@pytest.fixture
def accum():
    return Accumulator()
```

## 🧪 Pytest Test Filtering Options

Below are common ways to filter which tests run when using **pytest**:

| Method                              | Command                                                                                  | Description                                                                 |
|-------------------------------------|-------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| **Filter by directory**             | `python3 -m pytest tests`                                                                | Runs all tests in the `tests/` directory.                                   |
| **Filter by file**                  | `python3 -m pytest tests/test_accum.py`                                                   | Runs all tests inside a specific test file.                                 |
| **Filter by exact test name**       | `python3 -m pytest tests/test_accum.py::test_accumulator_cannot_set_count_directly`       | Runs one specific test function.                                            |
| **Filter by substring (`-k`)**      | `python3 -m pytest -k add`                                                                | Runs all tests with `"add"` in their name (case-insensitive).               |
| **Boolean logic with `-k`**         | `python3 -m pytest -k "one and not accum"`                                                | Runs tests with `"one"` in their name but excludes those containing `"accum"` |


## 🧩 Pytest Plugins

Pytest supports a wide range of plugins to extend its functionality.  
Here are some commonly used plugins and how to use them effectively.

---

### 1. **pytest-html** – Save test results to HTML reports

**Purpose:** Generate human-readable HTML test reports.  

**Installation:**

```bash
pip install pytest-html
```
**Usage:**

```bash
python3 -m pytest --html=report.html
```
 - Produces an HTML report of the test run.

 - Useful for sharing results with non-technical stakeholders or storing historical results.

### 2. **pytest-cov** - Code Coverage Reports

**Purpose:** Measure how much of your code is covered by tests

**Installation:**
``bash
pip install pytest-cov
``

**Usage examples:**

```bash
# Coverage for a specific directory
python3 -m pytest --cov=stuff

# Coverage for multiple directories
python3 -m pytest --cov=stuff --cov=other_dir

# Generate an HTML coverage report
python3 -m pytest --cov=stuff --cov-report html

# Include branch coverage (conditional logic coverage)
python3 -m pytest --cov=stuff --cov-branch
```
 - Helps identify untested code.
 - Useful for CI pipelines and ensuring critical code paths are tested.

### 3. **pytest-xdist** – Parallel text execution

**Purpose:** Run tests in parallel to speed up test execution.

**Installation:**

```bash
pip install pytest-xdist
```
**Usage:**

```bash
# Run tests using 4 parallel workers
python3 -m pytest -n 4
```
 - Can greatly reduce test runtime in large projects.

 - Supports distributing tests across multiple CPUs or machines.

### 4. **pytest-bdd** – Behavior-Driven Development (BDD)

**Purpose:** Write tests in a Gherkin-style Given-When-Then format.

**Installation:**

```bash
pip install pytest-bdd
```
**Key Concepts:**

 - **GIVEN:** Set up initial state
 - **WHEN:** Perform an action
 - **THEN:** Verify expected outcomes

**Example:**
```gherkin
Feature: Calculator
  Scenario: Add two numbers
    Given the calculator is cleared
    When I add 2 and 3
    Then the result should be 5
```
 - Bridges the gap between technical and non-technical stakeholders.
 - Encourages collaboration and readable tests.
PYTEST-BDD (BEHAVIOR DRIVEN DEVELOPMENT)
GIVEN-WHEN-THEN
GHERKIN

## 🌐 API Testing with `requests` in Python

**Purpose**

Python’s [`requests`](https://docs.python-requests.org/) library is a simple and powerful way to test REST APIs.

---

 **Installation:**

```bash
pip install requests
```

**Basic Usage:**
```python
import requests

# Send a GET request
response = requests.get("https://api.example.com/items")
print(response.status_code)
print(response.json())

# Send a POST request with JSON payload
payload = {"name": "Item 1", "price": 10.5}
response = requests.post("https://api.example.com/items", json=payload)
print(response.status_code)
print(response.json())
```

**Common Assertions:**
```python
import requests

def test_get_items():
    response = requests.get("https://api.example.com/items")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_create_item():
    payload = {"name": "New Item", "price": 12.99}
    response = requests.post("https://api.example.com/items", json=payload)
    assert response.status_code == 201
    assert response.json()["name"] == "New Item"
```

**Advanced Features:**
- Headers & Authentication
```python
headers = {"Authorization": "Bearer <token>"}
response = requests.get("https://api.example.com/items", headers=headers)
```
- Query Parameters
```python
params = {"page": 2, "limit": 10}
response = requests.get("https://api.example.com/items", params=params)
```

- Timeouts & Error Handling
```python
try:
    response = requests.get("https://api.example.com/items", timeout=5)
    response.raise_for_status()  # Raises HTTPError for 4xx/5xx
except requests.exceptions.RequestException as e:
    print("Request failed:", e)
```

**Fixture + Requests:**
```python
import pytest
import requests

@pytest.fixture
def api_base():
    return "https://api.example.com"

def test_list_items(api_base):
    response = requests.get(f"{api_base}/items")
    assert response.status_code == 200
```

## 🖥️ UI Testing with Playwright

UI tests help ensure that your application behaves correctly from the user's perspective.  
They simulate real browser interactions such as clicking, typing, navigating, and asserting visual or DOM changes.

Playwright is a fast, reliable, cross-browser automation framework that integrates beautifully with **pytest**.

---

## ✅ Why Use Playwright?

- Supports **Chromium, Firefox, WebKit**
- Fast execution with built-in parallelization
- Auto-waiting ensures stable tests
- Powerful selectors and tracing tools
- Tight integration with **pytest** via `pytest-playwright`

---

## 🛠 Installation

It’s recommended to install Playwright inside your project’s virtual environment:

```bash
pip install playwright pytest-playwright
playwright install-deps
playwright install
```

## 🚀 Running UI Tests
```bash
python3 -m pytest --headed     # shows browser
python3 -m pytest --browser chromium
python3 -m pytest --browser firefox
python3 -m pytest              # runs headless by default
```

## 📄 Basic Example Test
```python
# page is a playwright fixture automatically injected by pytest-playwright
def test_homepage_title(page):
    page.goto("https://example.com")
    assert page.title() == "Example Domain"
```

## 🧪 Example: Interacting With UI Elements
```python
def test_login_flow(page):
    page.goto("https://example.com/login")

    page.fill("#email", "user@example.com")
    page.fill("#password", "secret123")
    page.click("button[type=submit]")

    page.wait_for_selector("#dashboard")
    assert page.url.endswith("/dashboard")
```

## ⚙️ Useful Playwright Arguments for Pytest

When running Playwright tests with pytest, these command-line options can help you run tests in different modes, browsers, or with debugging tools enabled.

---

### 🖥️ Browser & Visibility Options

| Argument | Description |
|---------|-------------|
| `--headed` | Runs tests with the browser **visible** (non-headless). |
| `--headless` | Forces headless mode (default unless overridden). |
| `--browser chromium` | Run tests in **Chromium**. |
| `--browser firefox` | Run tests in **Firefox**. |
| `--browser webkit` | Run tests in **WebKit** (Safari engine). |
| `--slowmo 100` | Slows down actions by X ms to observe behavior. |

---

### 🌐 Device & Context Options

| Argument | Description |
|---------|-------------|
| `--device="iPhone 12"` | Emulates the browser using a specific device profile. |
| `--tracing on` | Enables tracing for all tests (recorded into `.zip`). |
| `--video on` | Records a video for each test. |
| `--screenshot on` | Saves screenshots automatically on failure. |

---

### 🧪 Test Selection & Parallelization

| Argument | Description |
|---------|-------------|
| `-k <pattern>` | Run only tests matching a substring. |
| `-m <marker>` | Run only tests with a specific marker (e.g., `-m ui`). |
| `-n auto` | (With xdist) Run tests in **parallel**. |

---

### 🐞 Debugging

| Argument | Description |
|---------|-------------|
| `--debug` | Opens Playwright Inspector for step-by-step debugging. |
| `PWDEBUG=1` | Environment variable enabling Inspector mode. |
| `page.pause()` | Pauses at runtime – opens inspector. |

Usage example:

```bash
python3 -m pytest --headed --browser chromium --slowmo 200
```