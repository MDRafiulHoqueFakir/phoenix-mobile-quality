# Contributing to PMQE

Thank you for your interest in contributing to the Phoenix Mobile Quality Engine (PMQE)! This guide will help you understand our standards and processes.

---

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [Getting Started](#getting-started)
3. [Page Object Model Standards](#page-object-model-standards)
4. [Adding New Page Objects](#adding-new-page-objects)
5. [Creating Test Cases](#creating-test-cases)
6. [Updating Locators](#updating-locators)
7. [Self-Healing Guidelines](#self-healing-guidelines)
8. [Performance Monitoring](#performance-monitoring)
9. [Pull Request Process](#pull-request-process)

---

## Code of Conduct

- Be respectful and inclusive
- Follow the established coding standards
- Provide clear commit messages
- Test your changes before submitting

---

## Getting Started

### 1. Fork and Clone
```bash
git clone <your-fork-url>
cd Appium
```

### 2. Create a Branch
```bash
git checkout -b feature/your-feature-name
```

### 3. Set Up Development Environment
```bash
pip install -r requirements.txt
```

---

## Page Object Model Standards

### Structure Requirements

All Page Objects must:

1. **Inherit from BaseScreen**
   ```python
   from pages.base_screen import BaseScreen
   
   class YourPage(BaseScreen):
       pass
   ```

2. **Define Locators as Class Attributes**
   ```python
   USERNAME_INPUT = (AppiumBy.ID, "com.example:id/username")
   ```

3. **Use Descriptive Method Names**
   ```python
   def enter_username(self, username: str):
       # Good: Clear action
   
   def username(self, text: str):
       # Bad: Unclear action
   ```

4. **Include Docstrings**
   ```python
   def login(self, username: str, password: str):
       """
       Perform complete login action.
       
       Args:
           username: Username to login with
           password: Password to login with
       """
   ```

5. **Use Locator Names in Method Calls**
   ```python
   self.enter_text(self.USERNAME_INPUT, username, locator_name="Username Input")
   ```

### Example Page Object

```python
"""
Dashboard Page Object Model
"""
import logging
from appium.webdriver.common.appiumby import AppiumBy
from .base_screen import BaseScreen

logger = logging.getLogger(__name__)


class DashboardPage(BaseScreen):
    """
    Dashboard Page Object Model
    """
    
    # Locators
    BALANCE_TEXT = (AppiumBy.ID, "com.example.fintech:id/balance")
    TRANSACTIONS_BUTTON = (AppiumBy.ID, "com.example.fintech:id/transactions")
    
    def __init__(self, driver):
        super().__init__(driver)
        logger.info("DashboardPage initialized")
    
    def get_balance(self) -> str:
        """
        Get current account balance.
        
        Returns:
            Balance text
        """
        return self.get_text(self.BALANCE_TEXT, locator_name="Balance Text")
    
    def click_transactions(self):
        """Navigate to transactions page"""
        self.click(self.TRANSACTIONS_BUTTON, locator_name="Transactions Button")
```

---

## Adding New Page Objects

### Step 1: Create Page Object File

Create a new file in `pages/` directory:
```bash
pages/dashboard_page.py
```

### Step 2: Implement Page Object

Follow the POM standards above.

### Step 3: Update `__init__.py`

```python
# pages/__init__.py
from .dashboard_page import DashboardPage

__all__ = ['DashboardPage']
```

### Step 4: Add Locators to Properties

Update `config/locators.properties`:
```properties
dashboard.balance.text=id:com.example.fintech:id/balance
dashboard.transactions.button=id:com.example.fintech:id/transactions
```

---

## Creating Test Cases

### Test File Structure

```python
"""
Test Suite Name
"""
import pytest
import allure
from pages.your_page import YourPage

@allure.feature("Feature Name")
@allure.epic("Epic Name")
class TestYourFeature:
    """
    Test suite description
    """
    
    @allure.story("Story Name")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Test description")
    @pytest.mark.smoke
    @pytest.mark.critical
    def test_your_scenario(self, driver, performance_monitor):
        """
        Test Case ID: TC-XXX-XXX
        Test description
        """
        page = YourPage(driver)
        
        with allure.step("Step description"):
            # Test steps
            pass
```

### Test Markers

Use appropriate markers:
- `@pytest.mark.smoke` - Smoke tests
- `@pytest.mark.regression` - Regression tests
- `@pytest.mark.performance` - Performance tests
- `@pytest.mark.critical` - Critical tests
- `@pytest.mark.android` - Android-specific
- `@pytest.mark.ios` - iOS-specific

### Test Case ID Format

Use format: `TC-XXX-XXX`
- Example: `TC-LOGIN-001`, `TC-DASHBOARD-005`

---

## Updating Locators

### Externalized Locators

Always externalize locators in `config/locators.properties`:

```properties
# Format: element.name=locator.strategy:locator.value
login.username.input=id:com.example.fintech:id/username
login.password.input=id:com.example.fintech:id/password
```

### Locator Strategies

Supported strategies:
- `id` - Resource ID
- `accessibility id` - Accessibility ID
- `xpath` - XPath
- `class name` - Class name

### Best Practices

1. **Use Stable Locators**: Prefer ID or Accessibility ID over XPath
2. **Avoid Hardcoded Text**: Use resource IDs when possible
3. **Document Locators**: Add comments in properties file
4. **Update Both Places**: Update both properties file and Page Object if needed

---

## Self-Healing Guidelines

### When to Rely on Self-Healing

Self-healing should be a **backup**, not the primary strategy:

1. **Primary Locator**: Use the most stable locator (ID, Accessibility ID)
2. **Self-Healing**: Automatically attempts alternatives if primary fails
3. **Logging**: All healing events are logged in Allure reports

### Testing Self-Healing

```python
def test_self_healing_demo(self, driver, performance_monitor):
    """Demonstrate self-healing mechanism"""
    page = YourPage(driver)
    
    # This may trigger self-healing if primary locator fails
    page.some_action()
    
    # Check healing log
    healing_log = page.get_healing_log()
    if healing_log:
        # Healing occurred
        pass
```

---

## Performance Monitoring

### Using Performance Monitor

The `performance_monitor` fixture is automatically available:

```python
def test_with_performance(self, driver, performance_monitor):
    # Metrics are automatically captured
    # Results attached to Allure report
    pass
```

### Custom Metrics

To add custom metrics, extend `PerformanceMonitor` class in `utils/performance_monitor.py`.

---

## Pull Request Process

### Before Submitting

1. **Run Tests**: Ensure all tests pass
   ```bash
   pytest
   ```

2. **Check Linting**: Run code quality checks
   ```bash
   flake8 pages/ tests/
   ```

3. **Update Documentation**: Update relevant docs if needed

4. **Test Locally**: Verify changes work as expected

### PR Checklist

- [ ] Code follows POM standards
- [ ] Tests are added/updated
- [ ] Locators are externalized
- [ ] Documentation is updated
- [ ] All tests pass
- [ ] No linting errors
- [ ] Test Case IDs are included
- [ ] Allure annotations are present

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] New Page Object
- [ ] New Test Case
- [ ] Bug Fix
- [ ] Enhancement
- [ ] Documentation

## Test Case IDs
- TC-XXX-XXX

## Screenshots (if applicable)
[Add screenshots]

## Checklist
- [ ] Code follows standards
- [ ] Tests pass
- [ ] Documentation updated
```

---

## Code Review Guidelines

### For Reviewers

1. **Check POM Compliance**: Ensure Page Objects follow standards
2. **Verify Locators**: Check if locators are externalized
3. **Test Coverage**: Ensure adequate test coverage
4. **Documentation**: Verify documentation is updated
5. **Performance**: Check for performance implications

### For Authors

1. **Respond Promptly**: Address review comments quickly
2. **Be Open to Feedback**: Accept constructive criticism
3. **Update PR**: Make requested changes
4. **Test Changes**: Verify changes after updates

---

## Additional Resources

- [Page Object Model Pattern](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)
- [Pytest Best Practices](https://docs.pytest.org/en/stable/goodpractices.html)
- [Allure Reporting](https://docs.qameta.io/allure/)

---

**Thank you for contributing to PMQE!** 🎉

