# Phoenix Mobile Quality Engine (PMQE)

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Appium](https://img.shields.io/badge/appium-2.0+-green.svg)
![Pytest](https://img.shields.io/badge/pytest-7.0+-yellow.svg)
![Azure DevOps](https://img.shields.io/badge/azure--devops-pipeline-blue)
![License](https://img.shields.io/badge/license-MIT-green)

**Phoenix Mobile Quality Engine (PMQE)** is an industry-standard, highly maintainable, and intelligent mobile test automation framework using Appium for high-volume FinTech applications. The framework supports both Android and iOS platforms and integrates best practices, advanced reporting, and intelligent features for reduced maintenance overhead.

---

## 📑 Table of Contents

- [Features](#-features)
- [Architecture](#-architecture)
- [Project Structure](#-project-structure)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Running Tests](#-running-tests)
- [Self-Healing Mechanism](#-self-healing-mechanism)
- [Performance Monitoring](#-performance-monitoring)
- [CI/CD Integration](#-cicd-integration)
- [Test Case Generation](#-test-case-generation)
- [Documentation](#-documentation)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🚀 Features

### Core Framework Features
- **Page Object Model (POM)**: Strict, industry-standard POM architecture with layered separation
- **Self-Healing Mechanism**: Intelligent locator recovery with automatic fallback strategies
- **Performance Monitoring**: Integrated CPU, memory, and battery metrics capture
- **Multi-Platform Support**: Android (UiAutomator2) and iOS (XCUITest)
- **Advanced Reporting**: Comprehensive Allure reports with screenshots, metrics, and traceability

### Intelligent Features
- **AI-Driven Test Generation**: Automatic test case scaffolding from Page Objects
- **Configurable Self-Healing**: Toggle-able healing mechanism with detailed logging
- **Azure DevOps Integration**: Full CI/CD pipeline with quality gates
- **Test Case Traceability**: Direct mapping to Azure DevOps Test Cases

### Best Practices
- **Externalized Configuration**: Properties-based configuration management
- **Externalized Locators**: Centralized locator management
- **Comprehensive Logging**: Detailed logging with healing events
- **Screenshot on Failure**: Automatic screenshot capture for debugging

---

## 🏗️ Architecture

### High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    Test Execution Layer                      │
│  (Pytest/Behave Test Cases with Allure Integration)         │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                   Page Object Model Layer                    │
│  (LoginPage, DashboardPage, etc. - Inherit from BaseScreen)│
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                    BaseScreen Layer                          │
│  (Common Appium Methods + Self-Healing Locator Wrapper)     │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                  Utility Layer                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ Self-Healing │  │ Performance  │  │   Config     │     │
│  │   Locator    │  │   Monitor    │  │   Loader     │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                  Appium WebDriver                            │
│              (UiAutomator2 / XCUITest)                       │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│              Mobile Device / Emulator                        │
└─────────────────────────────────────────────────────────────┘
```

### Component Relationships

1. **Test Cases** → Use **Page Objects** for interactions
2. **Page Objects** → Inherit from **BaseScreen** for common methods
3. **BaseScreen** → Uses **Self-Healing Locator** for element finding
4. **BaseScreen** → Uses **Config Loader** for configuration
5. **Test Fixtures** → Use **Performance Monitor** for metrics
6. **All Components** → Use **Config Loader** for settings

---

## 📂 Project Structure

```
Appium/
├── pages/                      # Page Object Model classes
│   ├── __init__.py
│   ├── base_screen.py          # Base class with common Appium methods
│   └── login_page.py           # Example Page Object (LoginPage)
├── tests/                      # Test suites
│   ├── __init__.py
│   └── test_login.py          # Example test suite
├── utils/                      # Utility modules
│   ├── __init__.py
│   ├── config_loader.py       # Configuration management
│   ├── locator_loader.py      # Locator management
│   ├── self_healing_locator.py # Self-healing mechanism
│   └── performance_monitor.py  # Performance metrics capture
├── config/                     # Configuration files
│   ├── app.properties         # Application configuration
│   └── locators.properties    # Externalized locators
├── tools/                      # Development tools
│   └── test_case_generator.py # AI-driven test generator
├── docs/                       # Documentation
│   ├── SETUP_GUIDE.md         # Setup instructions
│   ├── CONTRIBUTING.md        # Contribution guidelines
│   └── ARCHITECTURE.md        # Architecture details
├── conftest.py                # Pytest configuration and fixtures
├── pyproject.toml             # Poetry dependency management
├── requirements.txt           # Pip dependency management
├── azure-pipelines.yml        # Azure DevOps CI/CD pipeline
└── README.md                  # This file
```

---

## 🛠️ Prerequisites

Before setting up PMQE, ensure you have the following installed:

### Required Software
- **Python 3.8+**: [Download Python](https://www.python.org/downloads/)
- **Appium 2.x**: [Install Appium](https://appium.io/docs/en/2.0/quickstart/install/)
- **Node.js 14+**: Required for Appium
- **Java JDK 8+**: Required for Android automation
- **Android SDK**: For Android testing
- **Xcode**: For iOS testing (macOS only)

### Platform-Specific Requirements

#### Android
- Android SDK Platform Tools (adb)
- UiAutomator2 driver: `appium driver install uiautomator2`
- Android device or emulator

#### iOS
- Xcode Command Line Tools
- XCUITest driver: `appium driver install xcuitest`
- iOS Simulator or physical device
- Apple Developer account (for physical devices)

---

## 📦 Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Appium
```

### 2. Install Python Dependencies

**Using pip:**
```bash
pip install -r requirements.txt
```

**Using Poetry:**
```bash
poetry install
```

### 3. Install Appium Drivers

```bash
# Install UiAutomator2 driver (Android)
appium driver install uiautomator2

# Install XCUITest driver (iOS)
appium driver install xcuitest
```

### 4. Configure Appium Server

Update `config/app.properties` with your Appium server URL:
```properties
appium.server.url=http://localhost:4723
```

### 5. Configure Application Under Test

Update `config/app.properties` with your app details:
```properties
app.package=com.example.fintech
app.activity=com.example.fintech.MainActivity
app.path=./apps/fintech.apk
```

### 6. Verify Installation

```bash
# Verify Python dependencies
pytest --version

# Verify Appium
appium --version

# Verify connected devices (Android)
adb devices
```

---

## ⚙️ Configuration

### Application Configuration (`config/app.properties`)

Key configuration options:

```properties
# Self-Healing
self.healing.enabled=true
self.healing.max.attempts=3

# Performance Monitoring
performance.monitoring.enabled=true

# Test Execution
test.execution.timeout=300
test.implicit.wait=10
test.explicit.wait=20

# Screenshots
screenshot.on.failure=true
screenshot.directory=./screenshots
```

### Locators Configuration (`config/locators.properties`)

Externalize locators for maintainability:

```properties
login.username.input=id:com.example.fintech:id/username
login.password.input=id:com.example.fintech:id/password
login.submit.button=id:com.example.fintech:id/login_button
```

---

## 🧪 Running Tests

### Basic Test Execution

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_login.py

# Run with markers
pytest -m smoke
pytest -m regression
pytest -m critical

# Run with platform filter
pytest -m android
pytest -m ios
```

### Advanced Options

```bash
# Run with specific platform and device
pytest --platform android --device-id emulator-5554

# Run with custom Appium server
pytest --appium-url http://10.0.0.1:4723

# Run with HTML report
pytest --html=report.html

# Run with Allure
pytest --alluredir=allure-results
allure serve allure-results
```

### Parallel Execution

```bash
# Run tests in parallel (requires pytest-xdist)
pytest -n auto
```

---

## 🔧 Self-Healing Mechanism

The self-healing mechanism automatically attempts alternative locator strategies when the primary locator fails.

### How It Works

1. **Primary Locator Fails**: When an element cannot be found using the primary locator
2. **Backup Strategies**: Framework generates alternative locator strategies
3. **Automatic Recovery**: Attempts each backup strategy until element is found
4. **Logging**: All healing attempts are logged and reported in Allure

### Example

```python
# Primary locator (may fail)
USERNAME_INPUT = (AppiumBy.ID, "com.example.fintech:id/username")

# Self-healing will try:
# 1. Accessibility ID: "username"
# 2. XPath: "//*[@resource-id='com.example.fintech:id/username']"
# 3. XPath: "//*[@id='com.example.fintech:id/username']"
```

### Configuration

```properties
# Enable/disable self-healing
self.healing.enabled=true

# Maximum healing attempts
self.healing.max.attempts=3

# Log healing events
self.healing.log.enabled=true
```

---

## 📊 Performance Monitoring

Performance monitoring captures CPU, memory, and battery metrics during test execution.

### Metrics Captured

- **CPU Usage**: Application CPU consumption percentage
- **Memory Usage**: Application memory consumption (MB)
- **Battery Level**: Device battery level

### Usage

Performance monitoring is automatically enabled via the `performance_monitor` fixture:

```python
def test_example(driver, performance_monitor):
    # Metrics are automatically captured at start and end
    # Results are attached to Allure report
    pass
```

### Configuration

```properties
performance.monitoring.enabled=true
performance.metrics.cpu=true
performance.metrics.memory=true
performance.metrics.battery=true
```

---

## 🔄 CI/CD Integration

### Azure DevOps Pipeline

The framework includes a complete Azure DevOps pipeline (`azure-pipelines.yml`) that:

1. **Setup Stage**: Installs dependencies and Appium
2. **Test Execution Stage**: Runs test suite and generates reports
3. **Quality Gate Stage**: Checks failure threshold
4. **Cleanup Stage**: Cleans up environment

### Pipeline Features

- Automatic trigger on merge to main branch
- Appium server setup and management
- Test execution with Allure reporting
- Artifact publishing (reports, screenshots, logs)
- Quality gate with configurable failure threshold

### Quality Gate

The pipeline fails if critical test failures exceed the threshold (default: 2%):

```yaml
variables:
  failureThreshold: 2.0  # Percentage
```

---

## 🤖 Test Case Generation

The AI-driven test case generator automatically creates test methods from Page Objects.

### Usage

```python
from tools.test_case_generator import TestCaseGenerator
from pages.login_page import LoginPage

# Generate test class
generator = TestCaseGenerator(LoginPage)
generator.save_test_class("tests/generated/test_login_generated.py")
```

### Generated Output

The generator creates:
- Test class with proper structure
- Test methods for each Page Object method
- Allure annotations
- Pytest markers
- Placeholder assertions

### Customization

Review and customize generated tests:
- Add specific test data
- Implement assertions
- Add additional test scenarios

---

## 📚 Documentation

Comprehensive documentation is available in the `docs/` directory:

- **[SETUP_GUIDE.md](docs/SETUP_GUIDE.md)**: Detailed setup instructions
- **[CONTRIBUTING.md](docs/CONTRIBUTING.md)**: Contribution guidelines
- **[ARCHITECTURE.md](docs/ARCHITECTURE.md)**: Architecture details

---

## 🤝 Contributing

Please read [CONTRIBUTING.md](docs/CONTRIBUTING.md) for details on:
- Adding new Page Objects
- Creating test cases
- Updating locators
- Following POM standards

---

## 📄 License

This project is licensed under the MIT License.

---

## 📞 Contact

For questions or support, please contact the PMQE Team.

---

## 🎯 Quick Start Example

```python
import pytest
import allure
from pages.login_page import LoginPage

@allure.feature("Authentication")
class TestLogin:
    @pytest.mark.smoke
    def test_successful_login(self, driver, performance_monitor):
        login_page = LoginPage(driver)
        login_page.login("username", "password")
        # Add assertions
```

---

**Built with ❤️ for Quality Assurance**

