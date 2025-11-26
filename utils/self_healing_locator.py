"""
Self-Healing Locator Utility
Implements intelligent locator recovery mechanism for Appium
"""
import logging
from typing import Tuple, Optional, List
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import NoSuchElementException, TimeoutException

logger = logging.getLogger(__name__)


class SelfHealingLocator:
    """
    Self-healing locator mechanism for Appium
    Attempts alternative locator strategies when primary locator fails
    """
    
    def __init__(self, driver, enabled: bool = True, max_attempts: int = 3):
        """
        Initialize SelfHealingLocator
        
        Args:
            driver: Appium WebDriver instance
            enabled: Whether self-healing is enabled
            max_attempts: Maximum number of healing attempts
        """
        self.driver = driver
        self.enabled = enabled
        self.max_attempts = max_attempts
        self.healing_log: List[dict] = []
    
    def find_element(self, locator: Tuple[str, str], original_locator_name: str = "") -> Optional:
        """
        Find element with self-healing capability
        
        Args:
            locator: Tuple of (strategy, value)
            original_locator_name: Name of the locator for logging
            
        Returns:
            WebElement if found, None otherwise
        """
        strategy, value = locator
        
        try:
            # Try primary locator
            element = self.driver.find_element(strategy, value)
            return element
        except (NoSuchElementException, TimeoutException) as e:
            if not self.enabled:
                raise
            
            logger.warning(f"Primary locator failed: {strategy}='{value}' for {original_locator_name}")
            
            # Attempt self-healing
            return self._heal_locator(locator, original_locator_name)
    
    def _heal_locator(self, original_locator: Tuple[str, str], locator_name: str) -> Optional:
        """
        Attempt to heal a failed locator using alternative strategies
        
        Args:
            original_locator: Original (strategy, value) tuple
            locator_name: Name of the locator for logging
            
        Returns:
            WebElement if found, None otherwise
        """
        strategy, value = original_locator
        backup_strategies = self._generate_backup_strategies(strategy, value)
        
        healing_attempt = {
            'original_locator': f"{strategy}='{value}'",
            'locator_name': locator_name,
            'backup_attempts': []
        }
        
        for backup_strategy, backup_value in backup_strategies:
            try:
                logger.info(f"Trying backup strategy: {backup_strategy}='{backup_value}'")
                element = self.driver.find_element(backup_strategy, backup_value)
                
                healing_attempt['backup_attempts'].append({
                    'strategy': backup_strategy,
                    'value': backup_value,
                    'success': True
                })
                
                healing_attempt['healed'] = True
                healing_attempt['successful_strategy'] = f"{backup_strategy}='{backup_value}'"
                
                logger.info(f"Self-healing successful! Found element using: {backup_strategy}='{backup_value}'")
                self.healing_log.append(healing_attempt)
                
                return element
            except (NoSuchElementException, TimeoutException):
                healing_attempt['backup_attempts'].append({
                    'strategy': backup_strategy,
                    'value': backup_value,
                    'success': False
                })
                continue
        
        # All backup strategies failed
        healing_attempt['healed'] = False
        self.healing_log.append(healing_attempt)
        
        logger.error(f"Self-healing failed for locator: {strategy}='{value}'")
        raise NoSuchElementException(
            f"Could not find element after self-healing attempts. "
            f"Original: {strategy}='{value}', Attempted {len(backup_strategies)} backup strategies."
        )
    
    def _generate_backup_strategies(self, strategy: str, value: str) -> List[Tuple[str, str]]:
        """
        Generate backup locator strategies based on original strategy
        
        Args:
            strategy: Original locator strategy
            value: Original locator value
            
        Returns:
            List of (strategy, value) tuples to try
        """
        backup_strategies = []
        
        # Strategy: ID
        if strategy == AppiumBy.ID or strategy == "id":
            # Try accessibility ID
            backup_strategies.append((AppiumBy.ACCESSIBILITY_ID, value))
            # Try XPath with ID attribute
            backup_strategies.append((AppiumBy.XPATH, f"//*[@resource-id='{value}']"))
            backup_strategies.append((AppiumBy.XPATH, f"//*[@id='{value}']"))
            # Try class name if value looks like a class
            if '.' in value:
                backup_strategies.append((AppiumBy.CLASS_NAME, value.split('.')[-1]))
        
        # Strategy: Accessibility ID
        elif strategy == AppiumBy.ACCESSIBILITY_ID or strategy == "accessibility id":
            # Try ID
            backup_strategies.append((AppiumBy.ID, value))
            # Try XPath with content-desc or name
            backup_strategies.append((AppiumBy.XPATH, f"//*[@content-desc='{value}']"))
            backup_strategies.append((AppiumBy.XPATH, f"//*[@name='{value}']"))
            # Try partial text match
            backup_strategies.append((AppiumBy.XPATH, f"//*[contains(@text, '{value}')]"))
        
        # Strategy: XPath
        elif strategy == AppiumBy.XPATH or strategy == "xpath":
            # Extract potential ID or text from XPath
            import re
            # Try to extract resource-id
            id_match = re.search(r"@resource-id=['\"]([^'\"]+)['\"]", value)
            if id_match:
                backup_strategies.append((AppiumBy.ID, id_match.group(1)))
            # Try to extract text
            text_match = re.search(r"@text=['\"]([^'\"]+)['\"]", value)
            if text_match:
                backup_strategies.append((AppiumBy.XPATH, f"//*[@text='{text_match.group(1)}']"))
            # Try partial text
            if 'contains' in value:
                text_match = re.search(r"contains\(@text,\s*['\"]([^'\"]+)['\"]", value)
                if text_match:
                    backup_strategies.append((AppiumBy.XPATH, f"//*[contains(@text, '{text_match.group(1)}')]"))
        
        # Strategy: Class Name
        elif strategy == AppiumBy.CLASS_NAME or strategy == "class name":
            # Try XPath with class
            backup_strategies.append((AppiumBy.XPATH, f"//*[@class='{value}']"))
            # Try partial class match
            backup_strategies.append((AppiumBy.XPATH, f"//*[contains(@class, '{value}')]"))
        
        # Generic fallback: Try text-based search if value looks like text
        if not any(c in value for c in ['@', '/', '[', ']', '(', ')']):
            if len(value) > 3:  # Only for meaningful text
                backup_strategies.append((AppiumBy.XPATH, f"//*[@text='{value}']"))
                backup_strategies.append((AppiumBy.XPATH, f"//*[contains(@text, '{value}')]"))
        
        return backup_strategies[:self.max_attempts]
    
    def get_healing_log(self) -> List[dict]:
        """
        Get the healing attempt log
        
        Returns:
            List of healing attempt dictionaries
        """
        return self.healing_log
    
    def clear_healing_log(self):
        """Clear the healing attempt log"""
        self.healing_log = []

