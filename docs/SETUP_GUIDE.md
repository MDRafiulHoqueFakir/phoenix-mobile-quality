# PMQE Setup Guide

Complete step-by-step guide for setting up the Phoenix Mobile Quality Engine (PMQE) framework.

---

## Table of Contents

1. [System Requirements](#system-requirements)
2. [Installation Steps](#installation-steps)
3. [Platform-Specific Setup](#platform-specific-setup)
4. [Configuration](#configuration)
5. [Verification](#verification)
6. [Troubleshooting](#troubleshooting)

---

## System Requirements

### Operating System
- **Windows 10/11** (for Android testing)
- **macOS** (for iOS testing, or Android)
- **Linux** (for Android testing)

### Minimum Hardware
- **RAM**: 8GB (16GB recommended)
- **Storage**: 10GB free space
- **CPU**: Multi-core processor

---

## Installation Steps

### Step 1: Install Python

1. Download Python 3.8 or higher from [python.org](https://www.python.org/downloads/)
2. During installation, check "Add Python to PATH"
3. Verify installation:
   ```bash
   python --version
   pip --version
   ```

### Step 2: Install Node.js and npm

1. Download Node.js 14+ from [nodejs.org](https://nodejs.org/)
2. Verify installation:
   ```bash
   node --version
   npm --version
   ```

### Step 3: Install Appium

```bash
# Install Appium globally
npm install -g appium

# Verify installation
appium --version
```

### Step 4: Install Appium Drivers

#### Android (UiAutomator2)
```bash
appium driver install uiautomator2
```

#### iOS (XCUITest) - macOS only
```bash
appium driver install xcuitest
```

### Step 5: Install Python Dependencies

```bash
# Navigate to project directory
cd Appium

# Install dependencies
pip install -r requirements.txt
```

### Step 6: Install Android SDK (For Android Testing)

1. Download Android Studio from [developer.android.com](https://developer.android.com/studio)
2. Install Android SDK Platform Tools
3. Add to PATH:
   - Windows: `C:\Users\<username>\AppData\Local\Android\Sdk\platform-tools`
   - macOS/Linux: `~/Library/Android/sdk/platform-tools` or `~/Android/Sdk/platform-tools`

4. Verify ADB:
   ```bash
   adb version
   ```

### Step 7: Configure Environment Variables

#### Windows
```powershell
# Add to System Environment Variables
ANDROID_HOME=C:\Users\<username>\AppData\Local\Android\Sdk
PATH=%PATH%;%ANDROID_HOME%\platform-tools
```

#### macOS/Linux
```bash
# Add to ~/.bashrc or ~/.zshrc
export ANDROID_HOME=$HOME/Library/Android/sdk
export PATH=$PATH:$ANDROID_HOME/platform-tools
```

---

## Platform-Specific Setup

### Android Setup

#### 1. Enable Developer Options
1. Go to Settings → About Phone
2. Tap "Build Number" 7 times
3. Go back to Settings → Developer Options
4. Enable "USB Debugging"

#### 2. Connect Device
```bash
# Connect device via USB
adb devices

# Should show your device
# Example output:
# List of devices attached
# emulator-5554    device
```

#### 3. Install App on Device
```bash
# Install APK
adb install path/to/your/app.apk

# Or use Appium's app capability
```

### iOS Setup (macOS Only)

#### 1. Install Xcode
1. Download from Mac App Store
2. Install Command Line Tools:
   ```bash
   xcode-select --install
   ```

#### 2. Configure iOS Simulator
```bash
# List available simulators
xcrun simctl list devices

# Boot a simulator
xcrun simctl boot "iPhone 14"
```

#### 3. Install App on Simulator
```bash
# Install app using xcrun or Appium
xcrun simctl install booted path/to/your/app.app
```

---

## Configuration

### 1. Appium Server Configuration

Update `config/app.properties`:

```properties
# Appium Server
appium.server.url=http://localhost:4723
appium.server.timeout=30000
```

### 2. Application Configuration

Update `config/app.properties` with your app details:

```properties
# Android App
app.package=com.example.fintech
app.activity=com.example.fintech.MainActivity
app.path=./apps/fintech.apk

# iOS App (if applicable)
ios.bundle.id=com.example.fintech
app.path=./apps/fintech.ipa
```

### 3. Device Configuration

#### Android
```properties
android.platform.name=Android
android.automation.name=UiAutomator2
android.device.name=Android Device
```

#### iOS
```properties
ios.platform.name=iOS
ios.automation.name=XCUITest
ios.device.name=iPhone
```

### 4. Test Execution Configuration

```properties
test.execution.timeout=300
test.implicit.wait=10
test.explicit.wait=20
```

### 5. Self-Healing Configuration

```properties
self.healing.enabled=true
self.healing.max.attempts=3
self.healing.log.enabled=true
```

### 6. Performance Monitoring Configuration

```properties
performance.monitoring.enabled=true
performance.metrics.cpu=true
performance.metrics.memory=true
performance.metrics.battery=true
```

### 7. Screenshot Configuration

```properties
screenshot.on.failure=true
screenshot.on.pass=false
screenshot.directory=./screenshots
```

---

## Verification

### 1. Verify Python Setup
```bash
python --version
pip list | grep -E "pytest|appium|allure"
```

### 2. Verify Appium Setup
```bash
appium --version
appium driver list
```

### 3. Verify Android Setup
```bash
adb devices
adb shell getprop ro.build.version.release
```

### 4. Verify iOS Setup (macOS)
```bash
xcrun simctl list devices
instruments -s devices
```

### 5. Run Sample Test
```bash
# Start Appium server
appium

# In another terminal, run tests
pytest tests/test_login.py -v
```

---

## Troubleshooting

### Common Issues

#### Issue: Appium Server Not Starting
**Solution:**
```bash
# Check if port 4723 is in use
netstat -an | grep 4723

# Kill existing process
# Windows: taskkill /F /IM node.exe
# macOS/Linux: pkill -f appium

# Restart Appium
appium
```

#### Issue: Device Not Detected
**Solution:**
```bash
# Android
adb kill-server
adb start-server
adb devices

# iOS
xcrun simctl list devices
```

#### Issue: Driver Not Found
**Solution:**
```bash
# List installed drivers
appium driver list

# Install missing driver
appium driver install uiautomator2
appium driver install xcuitest
```

#### Issue: App Not Installing
**Solution:**
```bash
# Android - Check package name
adb shell pm list packages | grep your.package

# Uninstall existing app
adb uninstall com.example.fintech

# Reinstall
adb install path/to/app.apk
```

#### Issue: Permission Denied (Android)
**Solution:**
1. Enable USB Debugging on device
2. Accept USB debugging authorization prompt
3. Check device connection:
   ```bash
   adb devices
   ```

#### Issue: iOS Simulator Not Booting
**Solution:**
```bash
# List simulators
xcrun simctl list devices

# Boot specific simulator
xcrun simctl boot "iPhone 14"

# Or use Xcode → Window → Devices and Simulators
```

#### Issue: Python Import Errors
**Solution:**
```bash
# Verify virtual environment
python -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

#### Issue: Allure Report Not Generating
**Solution:**
```bash
# Install Allure commandline tool
# macOS: brew install allure
# Windows: Use Scoop or download from GitHub

# Generate report
allure generate allure-results --clean -o allure-report
allure serve allure-results
```

---

## Next Steps

After completing setup:

1. **Review Configuration**: Update `config/app.properties` with your app details
2. **Update Locators**: Add your app's locators to `config/locators.properties`
3. **Create Page Objects**: Follow the POM pattern in `pages/`
4. **Write Tests**: Create test cases in `tests/`
5. **Run Tests**: Execute tests and review Allure reports

---

## Additional Resources

- [Appium Documentation](https://appium.io/docs/en/2.0/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Allure Framework](https://docs.qameta.io/allure/)
- [Page Object Model Pattern](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)

---

**Setup Complete!** 🎉

You're now ready to start automating mobile tests with PMQE.

