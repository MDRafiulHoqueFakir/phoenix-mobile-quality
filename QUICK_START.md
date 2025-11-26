# PMQE Quick Start Guide

Get up and running with PMQE in 5 minutes!

---

## Prerequisites Check

```bash
# Check Python
python --version  # Should be 3.8+

# Check Node.js
node --version  # Should be 14+

# Check Appium
appium --version  # Should be 2.0+
```

---

## Quick Setup

### 1. Install Dependencies
```bash
cd Appium
pip install -r requirements.txt
```

### 2. Install Appium Drivers
```bash
appium driver install uiautomator2  # Android
appium driver install xcuitest     # iOS (macOS only)
```

### 3. Start Appium Server
```bash
appium
```

### 4. Configure Your App

Edit `config/app.properties`:
```properties
app.package=com.your.app
app.activity=com.your.app.MainActivity
```

### 5. Run Your First Test
```bash
pytest tests/test_login.py -v
```

---

## Project Structure Overview

```
Appium/
├── pages/              # Page Objects (your app screens)
├── tests/              # Test cases
├── utils/              # Utilities (self-healing, performance, config)
├── config/             # Configuration files
├── tools/              # Development tools (test generator)
└── docs/               # Documentation
```

---

## Creating Your First Test

### 1. Create a Page Object

`pages/home_page.py`:
```python
from appium.webdriver.common.appiumby import AppiumBy
from .base_screen import BaseScreen

class HomePage(BaseScreen):
    WELCOME_TEXT = (AppiumBy.ID, "com.example:id/welcome")
    
    def get_welcome_text(self):
        return self.get_text(self.WELCOME_TEXT, locator_name="Welcome Text")
```

### 2. Create a Test

`tests/test_home.py`:
```python
import pytest
import allure
from pages.home_page import HomePage

@allure.feature("Home")
class TestHome:
    @pytest.mark.smoke
    def test_welcome_message(self, driver, performance_monitor):
        page = HomePage(driver)
        text = page.get_welcome_text()
        assert "Welcome" in text
```

### 3. Run the Test
```bash
pytest tests/test_home.py -v
```

---

## Key Features

### Self-Healing
Automatically tries alternative locators if primary fails.

### Performance Monitoring
Captures CPU, memory, and battery metrics automatically.

### Allure Reports
```bash
pytest --alluredir=allure-results
allure serve allure-results
```

---

## Next Steps

1. Read [SETUP_GUIDE.md](docs/SETUP_GUIDE.md) for detailed setup
2. Read [CONTRIBUTING.md](docs/CONTRIBUTING.md) for coding standards
3. Explore [ARCHITECTURE.md](docs/ARCHITECTURE.md) for framework details

---

**Happy Testing!** 🚀

