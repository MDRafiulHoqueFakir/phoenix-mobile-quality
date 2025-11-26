"""
Login Page Object Model
Example implementation of a page object following PMQE standards
"""
import logging
from appium.webdriver.common.appiumby import AppiumBy
from .base_screen import BaseScreen
# Locators can be loaded from properties file if needed
# from utils.locator_loader import locators

logger = logging.getLogger(__name__)


class LoginPage(BaseScreen):
    """
    Login Page Object Model
    Encapsulates all login page elements and interactions
    """
    
    # Locators - Externalized approach (can also use locators.properties)
    # Primary locators
    USERNAME_INPUT = (AppiumBy.ID, "com.example.fintech:id/username")
    PASSWORD_INPUT = (AppiumBy.ID, "com.example.fintech:id/password")
    LOGIN_BUTTON = (AppiumBy.ID, "com.example.fintech:id/login_button")
    ERROR_MESSAGE = (AppiumBy.XPATH, "//android.widget.TextView[@text='Login failed']")
    FORGOT_PASSWORD_LINK = (AppiumBy.ACCESSIBILITY_ID, "Forgot Password")
    
    # Alternative locators for self-healing (fallback strategies)
    USERNAME_INPUT_ALT = (AppiumBy.ACCESSIBILITY_ID, "username")
    PASSWORD_INPUT_ALT = (AppiumBy.ACCESSIBILITY_ID, "password")
    LOGIN_BUTTON_ALT = (AppiumBy.XPATH, "//android.widget.Button[@text='Login']")
    
    def __init__(self, driver):
        """
        Initialize LoginPage
        
        Args:
            driver: Appium WebDriver instance
        """
        super().__init__(driver)
        logger.info("LoginPage initialized")
    
    def enter_username(self, username: str):
        """
        Enter username into the username field
        
        Args:
            username: Username to enter
        """
        self.enter_text(self.USERNAME_INPUT, username, locator_name="Username Input")
        logger.info(f"Entered username: {username}")
    
    def enter_password(self, password: str):
        """
        Enter password into the password field
        
        Args:
            password: Password to enter
        """
        self.enter_text(self.PASSWORD_INPUT, password, locator_name="Password Input")
        logger.info("Entered password")
    
    def click_login_button(self):
        """Click the login button"""
        self.click(self.LOGIN_BUTTON, locator_name="Login Button")
        logger.info("Clicked login button")
    
    def login(self, username: str, password: str):
        """
        Perform complete login action
        
        Args:
            username: Username to login with
            password: Password to login with
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
        logger.info(f"Login attempt completed for user: {username}")
    
    def get_error_message(self) -> str:
        """
        Get error message text if login fails
        
        Returns:
            Error message text
        """
        if self.is_element_visible(self.ERROR_MESSAGE, timeout=5):
            error_text = self.get_text(self.ERROR_MESSAGE, locator_name="Error Message")
            logger.info(f"Error message displayed: {error_text}")
            return error_text
        return ""
    
    def is_login_button_visible(self) -> bool:
        """
        Check if login button is visible
        
        Returns:
            True if login button is visible, False otherwise
        """
        return self.is_element_visible(self.LOGIN_BUTTON, timeout=5)
    
    def click_forgot_password(self):
        """Click the forgot password link"""
        self.click(self.FORGOT_PASSWORD_LINK, locator_name="Forgot Password Link")
        logger.info("Clicked forgot password link")
    
    def is_error_message_displayed(self) -> bool:
        """
        Check if error message is displayed
        
        Returns:
            True if error message is visible, False otherwise
        """
        return self.is_element_visible(self.ERROR_MESSAGE, timeout=5)

