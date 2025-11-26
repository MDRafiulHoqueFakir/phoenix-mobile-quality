# PMQE Architecture Documentation

Comprehensive architecture documentation for the Phoenix Mobile Quality Engine (PMQE).

---

## Table of Contents

1. [Overview](#overview)
2. [Architecture Layers](#architecture-layers)
3. [Component Details](#component-details)
4. [Data Flow](#data-flow)
5. [Design Patterns](#design-patterns)
6. [Integration Points](#integration-points)

---

## Overview

PMQE follows a layered architecture with clear separation of concerns:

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

---

## Architecture Layers

### 1. Test Execution Layer

**Purpose**: Define and execute test scenarios

**Components**:
- Test files (`tests/`)
- Pytest fixtures (`conftest.py`)
- Allure integration
- Behave BDD scenarios (optional)

**Responsibilities**:
- Test scenario definition
- Test data management
- Assertion logic
- Test reporting integration

**Example**:
```python
@allure.feature("Authentication")
class TestLogin:
    def test_successful_login(self, driver, performance_monitor):
        login_page = LoginPage(driver)
        login_page.login("user", "pass")
```

### 2. Page Object Model Layer

**Purpose**: Encapsulate page/screen interactions

**Components**:
- Page Object classes (`pages/`)
- Locator definitions
- Page-specific methods

**Responsibilities**:
- Element locator management
- Page interaction methods
- Business logic encapsulation
- Reusability

**Example**:
```python
class LoginPage(BaseScreen):
    USERNAME_INPUT = (AppiumBy.ID, "com.example:id/username")
    
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
```

### 3. BaseScreen Layer

**Purpose**: Provide common Appium functionality

**Components**:
- `BaseScreen` class
- Self-healing locator wrapper
- Common interaction methods

**Responsibilities**:
- Common Appium operations
- Self-healing mechanism
- Wait strategies
- Screenshot capture
- Logging

**Key Methods**:
- `find_element()` - Element finding with self-healing
- `click()` - Click with wait
- `enter_text()` - Text input
- `wait_for_element()` - Explicit waits
- `take_screenshot()` - Screenshot capture

### 4. Utility Layer

**Purpose**: Provide reusable utilities

**Components**:

#### Self-Healing Locator
- Automatic locator recovery
- Backup strategy generation
- Healing event logging

#### Performance Monitor
- CPU usage tracking
- Memory consumption tracking
- Battery level monitoring

#### Config Loader
- Configuration file parsing
- Environment variable support
- Locator loading

### 5. Appium WebDriver Layer

**Purpose**: Interface with mobile devices

**Components**:
- Appium WebDriver
- Platform-specific drivers (UiAutomator2, XCUITest)
- Device communication

---

## Component Details

### BaseScreen Class

```python
class BaseScreen:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.self_healing = SelfHealingLocator(driver)
    
    def find_element(self, locator, locator_name=""):
        # Uses self-healing mechanism
        return self.self_healing.find_element(locator, locator_name)
```

**Key Features**:
- Inherited by all Page Objects
- Provides common methods
- Integrates self-healing
- Handles waits and timeouts

### Self-Healing Locator

```python
class SelfHealingLocator:
    def find_element(self, locator, locator_name=""):
        try:
            # Try primary locator
            return driver.find_element(*locator)
        except NoSuchElementException:
            # Attempt healing
            return self._heal_locator(locator, locator_name)
```

**Healing Strategy**:
1. Try primary locator
2. If fails, generate backup strategies
3. Try each backup strategy
4. Log healing events
5. Return element or raise exception

### Performance Monitor

```python
class PerformanceMonitor:
    def start_monitoring(self):
        # Capture initial metrics
        self.start_metrics = self._capture_metrics()
    
    def stop_monitoring(self):
        # Capture final metrics
        self.end_metrics = self._capture_metrics()
        # Calculate delta
        return self.metrics
```

**Metrics Captured**:
- CPU usage percentage
- Memory consumption (MB)
- Battery level

### Config Loader

```python
class ConfigLoader:
    def __init__(self, config_file):
        self.config = {}
        self._load_config()
    
    def get(self, key, default=None):
        return self.config.get(key, default)
```

**Configuration Sources**:
1. Properties files (`config/app.properties`)
2. Environment variables
3. Command-line arguments

---

## Data Flow

### Test Execution Flow

```
1. Test Method Called
   ↓
2. Driver Fixture Creates Appium Session
   ↓
3. Performance Monitor Starts
   ↓
4. Page Object Initialized
   ↓
5. Page Object Methods Called
   ↓
6. BaseScreen Methods Execute
   ↓
7. Self-Healing Locator Finds Elements
   ↓
8. Appium WebDriver Interacts with Device
   ↓
9. Assertions Verify Results
   ↓
10. Performance Monitor Stops
   ↓
11. Screenshots Captured (on failure)
   ↓
12. Allure Report Generated
```

### Self-Healing Flow

```
1. Primary Locator Attempted
   ↓
2. Element Found? → Yes → Return Element
   ↓ No
3. Generate Backup Strategies
   ↓
4. Try Backup Strategy 1
   ↓
5. Element Found? → Yes → Log & Return
   ↓ No
6. Try Backup Strategy 2
   ↓
7. Continue until all strategies tried
   ↓
8. All Failed? → Raise Exception
```

---

## Design Patterns

### 1. Page Object Model (POM)

**Purpose**: Separate test logic from UI interaction

**Implementation**:
- Each screen/page has a corresponding Page Object class
- Page Objects inherit from `BaseScreen`
- Locators defined as class attributes
- Methods encapsulate page interactions

### 2. Factory Pattern

**Purpose**: Create driver instances based on platform

**Implementation**:
- `conftest.py` fixture creates appropriate driver
- Platform-specific options (UiAutomator2Options, XCUITestOptions)
- Configuration-driven driver creation

### 3. Strategy Pattern

**Purpose**: Self-healing locator strategies

**Implementation**:
- Different backup strategies for different locator types
- Strategy selection based on primary locator type
- Extensible strategy generation

### 4. Singleton Pattern

**Purpose**: Configuration management

**Implementation**:
- Global `config` and `locators` instances
- Single source of truth for configuration
- Lazy loading of configuration files

---

## Integration Points

### 1. Appium Server

**Integration**: HTTP REST API
- Default: `http://localhost:4723`
- Configurable via `appium.server.url`

**Communication**:
- WebDriver Protocol (W3C)
- Appium-specific commands

### 2. Allure Framework

**Integration**: Pytest plugin
- `allure-pytest` plugin
- Automatic test reporting
- Screenshot attachment
- Performance metrics attachment

### 3. Azure DevOps

**Integration**: YAML Pipeline
- `azure-pipelines.yml`
- Automatic test execution
- Artifact publishing
- Quality gates

### 4. Performance Monitoring

**Integration**: Platform-specific tools
- Android: `adb` commands
- iOS: `instruments` (future)

**Metrics Collection**:
- CPU: `dumpsys cpuinfo`
- Memory: `dumpsys meminfo`
- Battery: `dumpsys battery`

---

## Extension Points

### Adding New Page Objects

1. Create new class inheriting `BaseScreen`
2. Define locators as class attributes
3. Implement interaction methods
4. Add to `pages/__init__.py`

### Adding New Utilities

1. Create module in `utils/`
2. Follow existing utility patterns
3. Add to `utils/__init__.py`
4. Document usage

### Extending Self-Healing

1. Modify `_generate_backup_strategies()` in `SelfHealingLocator`
2. Add new strategy patterns
3. Test with various locator types

### Custom Reporting

1. Extend `conftest.py` hooks
2. Add custom Allure attachments
3. Integrate with external reporting tools

---

## Best Practices

1. **Separation of Concerns**: Each layer has distinct responsibilities
2. **Reusability**: Common functionality in BaseScreen
3. **Maintainability**: Externalized configuration and locators
4. **Testability**: Clear interfaces between components
5. **Extensibility**: Easy to add new features

---

**Architecture designed for scalability and maintainability** 🏗️

