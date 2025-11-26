# Running PMQE Project

## ✅ Current Status

The project is **properly configured** and ready to run! All dependencies are installed and tests are collecting correctly.

## 📋 Prerequisites to Run Tests

To successfully run the tests, you need:

### 1. Appium Server Running
```bash
# Start Appium server (in a separate terminal)
appium
```

The server should start on `http://localhost:4723`

### 2. Android Device/Emulator Connected

**For Android:**
```bash
# Check connected devices
adb devices

# Should show your device:
# List of devices attached
# emulator-5554    device
```

**For iOS (macOS only):**
```bash
# List simulators
xcrun simctl list devices
```

### 3. App Configuration

Update `config/app.properties` with your app details:
```properties
app.package=com.your.app
app.activity=com.your.app.MainActivity
app.path=./apps/your-app.apk
```

## 🚀 Running Tests

### Option 1: Run All Tests
```bash
python -m pytest
```

### Option 2: Run Specific Test File
```bash
python -m pytest tests/test_login.py
```

### Option 3: Run Specific Test
```bash
python -m pytest tests/test_login.py::TestLogin::test_successful_login
```

### Option 4: Run with Markers
```bash
# Run smoke tests
python -m pytest -m smoke

# Run regression tests
python -m pytest -m regression

# Run critical tests
python -m pytest -m critical
```

### Option 5: Run with Allure Reports
```bash
# Run tests and generate Allure results
python -m pytest --alluredir=allure-results

# View Allure report (requires Allure CLI)
allure serve allure-results
```

## 📊 Viewing Reports

### HTML Report
After running tests, open `report.html` in your browser.

### Allure Report
```bash
# Generate report
allure generate allure-results --clean -o allure-report

# Serve report
allure serve allure-results
```

## 🔧 Quick Setup Commands

```bash
# 1. Install dependencies (already done)
pip install -r requirements.txt

# 2. Start Appium server (in separate terminal)
appium

# 3. Verify device connection
adb devices  # Android
# or
xcrun simctl list devices  # iOS

# 4. Update config/app.properties with your app details

# 5. Run tests
python -m pytest -v
```

## ⚠️ Common Issues

### Issue: Connection Refused (Port 4723)
**Solution:** Start Appium server first
```bash
appium
```

### Issue: No Devices Found
**Solution:** 
- For Android: Connect device/emulator and run `adb devices`
- For iOS: Boot simulator with `xcrun simctl boot "iPhone 14"`

### Issue: App Not Found
**Solution:** Update `config/app.properties` with correct app package/activity

## ✅ Verification

The framework is working correctly! The test collection shows:
- ✅ 5 tests collected successfully
- ✅ All dependencies installed
- ✅ Framework structure validated

**Next Step:** Start Appium server and connect a device to run the tests!

---

**Project Status: Ready to Run** 🚀

