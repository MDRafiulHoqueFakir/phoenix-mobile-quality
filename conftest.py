"""
Pytest Configuration and Fixtures
Provides shared fixtures for test execution
"""
import pytest
import allure
import logging
import requests
from urllib.parse import urlparse
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from utils.config_loader import config
from utils.performance_monitor import PerformanceMonitor

logger = logging.getLogger(__name__)


def pytest_addoption(parser):
    """Add custom command line options"""
    parser.addoption(
        "--platform",
        action="store",
        default="android",
        help="Platform to run tests on: android, ios"
    )
    parser.addoption(
        "--device-id",
        action="store",
        default=None,
        help="Device UDID or serial number"
    )
    parser.addoption(
        "--appium-url",
        action="store",
        default=None,
        help="Appium server URL"
    )


@pytest.fixture(scope="session")
def appium_server_url(request):
    """Get Appium server URL"""
    url = request.config.getoption("--appium-url")
    return url or config.get("appium.server.url", "http://localhost:4723")


@pytest.fixture(scope="session")
def platform(request):
    """Get platform name"""
    return request.config.getoption("--platform").lower()


@pytest.fixture(scope="session")
def device_id(request):
    """Get device ID"""
    return request.config.getoption("--device-id")


def _check_appium_server(url: str) -> bool:
    """
    Check if Appium server is running and accessible
    
    Args:
        url: Appium server URL
        
    Returns:
        True if server is accessible, False otherwise
    """
    try:
        parsed_url = urlparse(url)
        base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"
        response = requests.get(f"{base_url}/status", timeout=5)
        return response.status_code == 200
    except Exception as e:
        logger.debug(f"Appium server check failed: {e}")
        return False


@pytest.fixture(scope="function")
def driver(request, appium_server_url, platform, device_id):
    """
    Create and manage Appium WebDriver instance
    Provides driver for each test function
    """
    # Check if Appium server is running
    if not _check_appium_server(appium_server_url):
        error_msg = (
            f"\n{'='*80}\n"
            f"ERROR: Appium server is not running or not accessible!\n"
            f"{'='*80}\n"
            f"Server URL: {appium_server_url}\n\n"
            f"To fix this issue:\n"
            f"1. Start Appium server in a separate terminal:\n"
            f"   appium\n\n"
            f"2. Or specify a different Appium server URL:\n"
            f"   pytest --appium-url=http://your-server:4723\n\n"
            f"3. Verify the server is running:\n"
            f"   curl {appium_server_url}/status\n"
            f"{'='*80}\n"
        )
        logger.error(error_msg)
        pytest.skip(error_msg)
    
    # Get device ID from config if not provided
    udid = device_id or config.get("android.device.name", "emulator-5554")
    
    # Setup desired capabilities based on platform
    if platform == "android":
        options = UiAutomator2Options()
        options.platform_name = config.get("android.platform.name", "Android")
        options.automation_name = config.get("android.automation.name", "UiAutomator2")
        options.device_name = config.get("android.device.name", "Android Device")
        options.udid = udid
        
        # App configuration
        app_package = config.get("app.package")
        app_activity = config.get("app.activity")
        app_path = config.get("app.path")
        
        if app_path:
            options.app = app_path
        elif app_package and app_activity:
            options.app_package = app_package
            options.app_activity = app_activity
        
        options.no_reset = config.get_boolean("app.no.reset", True)
        options.full_reset = config.get_boolean("app.full.reset", False)
        
    elif platform == "ios":
        options = XCUITestOptions()
        options.platform_name = config.get("ios.platform.name", "iOS")
        options.automation_name = config.get("ios.automation.name", "XCUITest")
        options.device_name = config.get("ios.device.name", "iPhone")
        options.udid = udid
        
        bundle_id = config.get("app.package")
        if bundle_id:
            options.bundle_id = bundle_id
        
        app_path = config.get("app.path")
        if app_path:
            options.app = app_path
        
    else:
        raise ValueError(f"Unsupported platform: {platform}")
    
    # Create driver
    logger.info(f"Creating Appium driver for {platform} on {udid}")
    try:
        driver = webdriver.Remote(appium_server_url, options=options)
    except Exception as e:
        error_str = str(e)
        
        # Check for specific driver installation error
        if "Could not find a driver" in error_str or "Could not find installed driver" in error_str:
            driver_name = "UiAutomator2" if platform == "android" else "XCUITest"
            error_msg = (
                f"\n{'='*80}\n"
                f"ERROR: Appium Driver Not Installed!\n"
                f"{'='*80}\n"
                f"Platform: {platform}\n"
                f"Required Driver: {driver_name}\n"
                f"Server URL: {appium_server_url}\n\n"
                f"The Appium server is running, but the {driver_name} driver is not installed.\n\n"
                f"To fix this:\n"
                f"1. Install the required driver:\n"
                f"   appium driver install {driver_name.lower()}\n\n"
                f"2. Verify installation:\n"
                f"   appium driver list --installed\n\n"
                f"3. Restart Appium server after installation\n"
                f"{'='*80}\n"
            )
        elif "Connection refused" in error_str or "actively refused" in error_str:
            error_msg = (
                f"\n{'='*80}\n"
                f"ERROR: Appium server is not running or not accessible!\n"
                f"{'='*80}\n"
                f"Server URL: {appium_server_url}\n\n"
                f"To fix this issue:\n"
                f"1. Start Appium server in a separate terminal:\n"
                f"   appium\n\n"
                f"2. Or specify a different Appium server URL:\n"
                f"   pytest --appium-url=http://your-server:4723\n\n"
                f"3. Verify the server is running:\n"
                f"   curl {appium_server_url}/status\n"
                f"{'='*80}\n"
            )
        else:
            error_msg = (
                f"\n{'='*80}\n"
                f"ERROR: Failed to create Appium driver!\n"
                f"{'='*80}\n"
                f"Platform: {platform}\n"
                f"Device ID: {udid}\n"
                f"Server URL: {appium_server_url}\n"
                f"Error: {error_str}\n\n"
                f"Possible causes:\n"
                f"1. Appium server is not running\n"
                f"2. Device/emulator is not connected\n"
                f"3. App package/activity is incorrect\n"
                f"4. Appium driver (UiAutomator2/XCUITest) is not installed\n\n"
                f"To fix:\n"
                f"- Start Appium server: appium\n"
                f"- Check device connection: adb devices (Android) or xcrun simctl list devices (iOS)\n"
                f"- Verify app configuration in config/app.properties\n"
                f"- Install Appium drivers: appium driver install uiautomator2 (Android)\n"
                f"{'='*80}\n"
            )
        logger.error(error_msg)
        raise ConnectionError(error_msg) from e
    
    # Set implicit wait
    driver.implicitly_wait(config.get_int("test.implicit.wait", 10))
    
    # Attach device info to Allure
    allure.dynamic.label("platform", platform)
    allure.dynamic.label("device_id", udid)
    allure.dynamic.label("appium_version", driver.capabilities.get("appium:appiumVersion", "unknown"))
    
    yield driver
    
    # Cleanup
    try:
        driver.quit()
        logger.info("Driver session closed")
    except Exception as e:
        logger.warning(f"Error closing driver: {e}")


@pytest.fixture(scope="function")
def performance_monitor(request, driver, platform):
    """
    Performance monitoring fixture
    Captures performance metrics during test execution
    """
    if not config.get_boolean("performance.monitoring.enabled", True):
        yield None
        return
    
    device_id = driver.capabilities.get("udid") or driver.capabilities.get("deviceName", "unknown")
    app_package = config.get("app.package", "unknown")
    
    monitor = PerformanceMonitor(device_id, app_package, platform)
    monitor.start_monitoring()
    
    yield monitor
    
    # Stop monitoring and attach metrics to Allure
    metrics = monitor.stop_monitoring()
    
    if metrics:
        import json
        metrics_json = json.dumps(metrics, indent=2)
        allure.attach(
            metrics_json,
            name="Performance Metrics",
            attachment_type=allure.attachment_type.JSON
        )
        
        # Log healing events if any
        healing_log = getattr(driver, 'healing_log', [])
        if healing_log:
            healing_json = json.dumps(healing_log, indent=2)
            allure.attach(
                healing_json,
                name="Self-Healing Log",
                attachment_type=allure.attachment_type.JSON
            )


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to capture screenshots on test failure
    """
    outcome = yield
    rep = outcome.get_result()
    
    # Take screenshot on failure
    if rep.when == "call" and rep.failed:
        if "driver" in item.fixturenames:
            driver = item.funcargs.get("driver")
            if driver:
                try:
                    screenshot_path = driver.save_screenshot(
                        f"./screenshots/failure_{item.name}_{rep.when}.png"
                    )
                    allure.attach.file(
                        screenshot_path,
                        name=f"Screenshot on Failure: {item.name}",
                        attachment_type=allure.attachment_type.PNG
                    )
                except Exception as e:
                    logger.warning(f"Failed to capture screenshot: {e}")

