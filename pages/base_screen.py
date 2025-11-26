"""
Base Screen Class
Provides common Appium functionalities for all page objects
"""
import logging
import allure
from typing import Tuple, Optional, List
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from utils.config_loader import config
from utils.self_healing_locator import SelfHealingLocator

logger = logging.getLogger(__name__)


class BaseScreen:
    """
    Base class for all page objects in the PMQE framework
    Provides common Appium methods and self-healing capabilities
    """
    
    def __init__(self, driver: webdriver.Remote):
        """
        Initialize BaseScreen with Appium driver
        
        Args:
            driver: Appium WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(
            driver,
            timeout=config.get_int('test.explicit.wait', 20)
        )
        
        # Initialize self-healing locator
        self.healing_enabled = config.get_boolean('self.healing.enabled', True)
        self.self_healing = SelfHealingLocator(
            driver,
            enabled=self.healing_enabled,
            max_attempts=config.get_int('self.healing.max.attempts', 3)
        )
    
    def find_element(self, locator: Tuple[str, str], locator_name: str = "") -> Optional:
        """
        Find element with self-healing capability
        
        Args:
            locator: Tuple of (strategy, value)
            locator_name: Name of the locator for logging
            
        Returns:
            WebElement if found
        """
        try:
            return self.self_healing.find_element(locator, locator_name)
        except NoSuchElementException as e:
            logger.error(f"Element not found: {locator_name or locator}")
            raise
    
    def wait_for_element(self, locator: Tuple[str, str], timeout: Optional[int] = None, locator_name: str = "") -> Optional:
        """
        Wait for element to be visible
        
        Args:
            locator: Tuple of (strategy, value)
            timeout: Optional timeout override
            locator_name: Name of the locator for logging
            
        Returns:
            WebElement when visible
        """
        wait_time = timeout or config.get_int('test.explicit.wait', 20)
        wait = WebDriverWait(self.driver, wait_time)
        
        try:
            element = wait.until(EC.presence_of_element_located(locator))
            return element
        except TimeoutException:
            # Try self-healing if enabled
            if self.healing_enabled:
                logger.warning(f"Element not found with primary locator, attempting self-healing: {locator_name or locator}")
                return self.self_healing.find_element(locator, locator_name)
            raise
    
    def wait_for_element_visible(self, locator: Tuple[str, str], timeout: Optional[int] = None, locator_name: str = "") -> Optional:
        """
        Wait for element to be visible
        
        Args:
            locator: Tuple of (strategy, value)
            timeout: Optional timeout override
            locator_name: Name of the locator for logging
            
        Returns:
            WebElement when visible
        """
        wait_time = timeout or config.get_int('test.explicit.wait', 20)
        wait = WebDriverWait(self.driver, wait_time)
        
        try:
            element = wait.until(EC.visibility_of_element_located(locator))
            return element
        except TimeoutException:
            if self.healing_enabled:
                logger.warning(f"Element not visible with primary locator, attempting self-healing: {locator_name or locator}")
                return self.self_healing.find_element(locator, locator_name)
            raise
    
    def click(self, locator: Tuple[str, str], locator_name: str = ""):
        """
        Click on an element
        
        Args:
            locator: Tuple of (strategy, value)
            locator_name: Name of the locator for logging
        """
        element = self.wait_for_element_clickable(locator, locator_name=locator_name)
        element.click()
        logger.info(f"Clicked element: {locator_name or locator}")
    
    def wait_for_element_clickable(self, locator: Tuple[str, str], timeout: Optional[int] = None, locator_name: str = "") -> Optional:
        """
        Wait for element to be clickable
        
        Args:
            locator: Tuple of (strategy, value)
            timeout: Optional timeout override
            locator_name: Name of the locator for logging
            
        Returns:
            WebElement when clickable
        """
        wait_time = timeout or config.get_int('test.explicit.wait', 20)
        wait = WebDriverWait(self.driver, wait_time)
        
        try:
            element = wait.until(EC.element_to_be_clickable(locator))
            return element
        except TimeoutException:
            if self.healing_enabled:
                logger.warning(f"Element not clickable with primary locator, attempting self-healing: {locator_name or locator}")
                return self.self_healing.find_element(locator, locator_name)
            raise
    
    def enter_text(self, locator: Tuple[str, str], text: str, clear_first: bool = True, locator_name: str = ""):
        """
        Enter text into an input field
        
        Args:
            locator: Tuple of (strategy, value)
            text: Text to enter
            clear_first: Whether to clear the field first
            locator_name: Name of the locator for logging
        """
        element = self.wait_for_element_visible(locator, locator_name=locator_name)
        if clear_first:
            element.clear()
        element.send_keys(text)
        logger.info(f"Entered text into: {locator_name or locator}")
    
    def get_text(self, locator: Tuple[str, str], locator_name: str = "") -> str:
        """
        Get text from an element
        
        Args:
            locator: Tuple of (strategy, value)
            locator_name: Name of the locator for logging
            
        Returns:
            Element text
        """
        element = self.wait_for_element_visible(locator, locator_name=locator_name)
        text = element.text
        logger.info(f"Retrieved text from {locator_name or locator}: {text}")
        return text
    
    def is_element_present(self, locator: Tuple[str, str], timeout: int = 5) -> bool:
        """
        Check if element is present
        
        Args:
            locator: Tuple of (strategy, value)
            timeout: Timeout in seconds
            
        Returns:
            True if element is present, False otherwise
        """
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            return False
    
    def is_element_visible(self, locator: Tuple[str, str], timeout: int = 5) -> bool:
        """
        Check if element is visible
        
        Args:
            locator: Tuple of (strategy, value)
            timeout: Timeout in seconds
            
        Returns:
            True if element is visible, False otherwise
        """
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
    
    def scroll_to_element(self, locator: Tuple[str, str], locator_name: str = ""):
        """
        Scroll to an element
        
        Args:
            locator: Tuple of (strategy, value)
            locator_name: Name of the locator for logging
        """
        element = self.find_element(locator, locator_name)
        self.driver.execute_script("mobile: scroll", {"element": element.id})
        logger.info(f"Scrolled to element: {locator_name or locator}")
    
    def swipe(self, start_x: int, start_y: int, end_x: int, end_y: int, duration: int = 1000):
        """
        Perform swipe gesture
        
        Args:
            start_x: Start X coordinate
            start_y: Start Y coordinate
            end_x: End X coordinate
            end_y: End Y coordinate
            duration: Swipe duration in milliseconds
        """
        self.driver.swipe(start_x, start_y, end_x, end_y, duration)
        logger.info(f"Performed swipe from ({start_x}, {start_y}) to ({end_x}, {end_y})")
    
    def swipe_up(self, duration: int = 1000):
        """Swipe up on the screen"""
        size = self.driver.get_window_size()
        start_x = size['width'] // 2
        start_y = int(size['height'] * 0.8)
        end_y = int(size['height'] * 0.2)
        self.swipe(start_x, start_y, start_x, end_y, duration)
    
    def swipe_down(self, duration: int = 1000):
        """Swipe down on the screen"""
        size = self.driver.get_window_size()
        start_x = size['width'] // 2
        start_y = int(size['height'] * 0.2)
        end_y = int(size['height'] * 0.8)
        self.swipe(start_x, start_y, start_x, end_y, duration)
    
    def take_screenshot(self, filename: str = None) -> str:
        """
        Take a screenshot
        
        Args:
            filename: Optional filename for the screenshot
            
        Returns:
            Path to the screenshot file
        """
        import os
        from datetime import datetime
        
        screenshot_dir = config.get('screenshot.directory', './screenshots')
        os.makedirs(screenshot_dir, exist_ok=True)
        
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"screenshot_{timestamp}.png"
        
        filepath = os.path.join(screenshot_dir, filename)
        self.driver.save_screenshot(filepath)
        
        # Attach to Allure report
        allure.attach.file(
            filepath,
            name=filename,
            attachment_type=allure.attachment_type.PNG
        )
        
        logger.info(f"Screenshot saved: {filepath}")
        return filepath
    
    def get_healing_log(self) -> List[dict]:
        """
        Get self-healing attempt log
        
        Returns:
            List of healing attempt dictionaries
        """
        return self.self_healing.get_healing_log()

