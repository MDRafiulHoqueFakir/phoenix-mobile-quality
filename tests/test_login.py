"""
Login Tests
Example test suite demonstrating PMQE framework usage
"""
import sys
import os
from pathlib import Path

# Add project root to Python path for direct execution
project_root = Path(__file__).parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

import pytest
import allure
import logging
from pages.login_page import LoginPage

logger = logging.getLogger(__name__)


@allure.feature("Authentication")
@allure.epic("User Management")
class TestLogin:
    """
    Test suite for login functionality
    Demonstrates Page Object Model, Allure reporting, and test categorization
    """
    
    @allure.story("Successful Login")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Test successful login with valid credentials")
    @pytest.mark.smoke
    @pytest.mark.critical
    @pytest.mark.android
    def test_successful_login(self, driver, performance_monitor):
        """
        Test Case ID: TC-LOGIN-001
        Verify that a user can successfully login with valid credentials
        """
        login_page = LoginPage(driver)
        
        with allure.step("Navigate to login page"):
            # Assuming app starts at login page
            assert login_page.is_login_button_visible(), "Login button should be visible"
        
        with allure.step("Enter valid credentials"):
            login_page.enter_username("valid_user")
            login_page.enter_password("valid_password")
        
        with allure.step("Click login button"):
            login_page.click_login_button()
        
        with allure.step("Verify login success"):
            # Add assertion based on your app's behavior
            # For example, check if dashboard is displayed
            # assert dashboard_page.is_displayed(), "Dashboard should be displayed after login"
            pass
    
    @allure.story("Failed Login")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.description("Test login failure with invalid credentials")
    @pytest.mark.regression
    @pytest.mark.android
    def test_failed_login_invalid_credentials(self, driver, performance_monitor):
        """
        Test Case ID: TC-LOGIN-002
        Verify that login fails with invalid credentials and error message is displayed
        """
        login_page = LoginPage(driver)
        
        with allure.step("Enter invalid credentials"):
            login_page.enter_username("invalid_user")
            login_page.enter_password("wrong_password")
        
        with allure.step("Click login button"):
            login_page.click_login_button()
        
        with allure.step("Verify error message is displayed"):
            assert login_page.is_error_message_displayed(), "Error message should be displayed"
            error_text = login_page.get_error_message()
            assert "login" in error_text.lower() or "invalid" in error_text.lower(), \
                f"Error message should indicate login failure, got: {error_text}"
    
    @allure.story("Login Validation")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Test login with empty credentials")
    @pytest.mark.regression
    @pytest.mark.android
    def test_login_empty_credentials(self, driver, performance_monitor):
        """
        Test Case ID: TC-LOGIN-003
        Verify that login button is disabled or error is shown for empty credentials
        """
        login_page = LoginPage(driver)
        
        with allure.step("Attempt login with empty credentials"):
            login_page.enter_username("")
            login_page.enter_password("")
        
        with allure.step("Verify validation"):
            # This depends on your app's behavior
            # Option 1: Button is disabled
            # Option 2: Error message is shown
            # Option 3: Button is enabled but shows error on click
            login_page.click_login_button()
            assert login_page.is_error_message_displayed(), \
                "Error message should be displayed for empty credentials"
    
    @allure.story("Forgot Password")
    @allure.severity(allure.severity_level.MINOR)
    @allure.description("Test forgot password link functionality")
    @pytest.mark.regression
    @pytest.mark.android
    def test_forgot_password_link(self, driver, performance_monitor):
        """
        Test Case ID: TC-LOGIN-004
        Verify that forgot password link is clickable and navigates correctly
        """
        login_page = LoginPage(driver)
        
        with allure.step("Click forgot password link"):
            login_page.click_forgot_password()
        
        with allure.step("Verify navigation to forgot password page"):
            # Add assertion based on your app's behavior
            # For example, check if forgot password page is displayed
            pass
    
    @allure.story("Self-Healing Demo")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Demonstrate self-healing mechanism")
    @pytest.mark.regression
    @pytest.mark.android
    def test_self_healing_demo(self, driver, performance_monitor):
        """
        Test Case ID: TC-LOGIN-005
        Demonstrate self-healing mechanism when primary locator fails
        """
        login_page = LoginPage(driver)
        
        with allure.step("Attempt to interact with element (may trigger self-healing)"):
            # This test demonstrates that even if primary locator fails,
            # the framework will attempt alternative strategies
            login_page.enter_username("test_user")
            
            # Check healing log
            healing_log = login_page.get_healing_log()
            if healing_log:
                allure.attach(
                    str(healing_log),
                    name="Self-Healing Events",
                    attachment_type=allure.attachment_type.TEXT
                )
                logger.info(f"Self-healing events occurred: {len(healing_log)}")


if __name__ == "__main__":
    """
    Allow running tests directly with: python tests/test_login.py
    Note: Tests should normally be run via pytest for full functionality
    """
    print("=" * 80)
    print("PMQE Test Suite - Login Tests")
    print("=" * 80)
    print("\nTo run these tests properly, use pytest:")
    print("  python -m pytest tests/test_login.py -v")
    print("\nOr run all tests:")
    print("  python -m pytest -v")
    print("\nRunning tests via pytest now...\n")
    print("=" * 80)
    
    # Run tests using pytest
    exit_code = pytest.main([__file__, "-v", "-s"])
    sys.exit(exit_code)

