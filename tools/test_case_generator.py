"""
AI-Driven Test Case Generator
Proof-of-Concept module for automatic test case generation based on Page Objects
"""
import inspect
import ast
import re
from typing import List, Dict, Optional
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class TestCaseGenerator:
    """
    AI-Driven Test Case Generator
    Analyzes Page Object classes and generates skeletal test methods
    """
    
    def __init__(self, page_object_class):
        """
        Initialize TestCaseGenerator with a Page Object class
        
        Args:
            page_object_class: The Page Object class to analyze
        """
        self.page_class = page_object_class
        self.class_name = page_object_class.__name__
        self.methods = self._extract_interaction_methods()
    
    def _extract_interaction_methods(self) -> List[Dict]:
        """
        Extract interaction methods from the Page Object class
        
        Returns:
            List of method information dictionaries
        """
        methods = []
        
        for name, method in inspect.getmembers(self.page_class, predicate=inspect.isfunction):
            # Skip private methods and inherited methods from BaseScreen
            if not name.startswith('_') and name not in ['__init__']:
                # Check if it's defined in the page class (not inherited)
                if hasattr(method, '__qualname__') and self.class_name in method.__qualname__:
                    sig = inspect.signature(method)
                    params = list(sig.parameters.keys())
                    # Remove 'self' parameter
                    if 'self' in params:
                        params.remove('self')
                    
                    methods.append({
                        'name': name,
                        'parameters': params,
                        'docstring': inspect.getdoc(method) or '',
                        'signature': str(sig)
                    })
        
        return methods
    
    def generate_test_method(self, method_name: str, test_scenario: str = "positive") -> str:
        """
        Generate a test method for a specific page object method
        
        Args:
            method_name: Name of the method to generate test for
            test_scenario: Type of test scenario (positive, negative, edge_case)
            
        Returns:
            Generated test method code as string
        """
        method_info = next((m for m in self.methods if m['name'] == method_name), None)
        
        if not method_info:
            return f"# Method '{method_name}' not found in {self.class_name}"
        
        # Generate test method name
        test_method_name = f"test_{method_name}_{test_scenario}"
        
        # Generate test code
        test_code = f"""
    @allure.story("{method_name.replace('_', ' ').title()}")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def {test_method_name}(self, driver, performance_monitor):
        \"\"\"
        Auto-generated test for {self.class_name}.{method_name}()
        Test Scenario: {test_scenario}
        
        Original Method: {method_info['signature']}
        {method_info['docstring']}
        \"\"\"
        page = {self.class_name}(driver)
        
        with allure.step("Initialize {self.class_name}"):
            # Page object initialized
            pass
        
        with allure.step("Execute {method_name}()"):
            # TODO: Provide appropriate parameters based on method signature
            # Method parameters: {', '.join(method_info['parameters']) if method_info['parameters'] else 'None'}
"""
        
        # Add method call with placeholder parameters
        params = method_info['parameters']
        if params:
            # Generate placeholder values
            param_values = []
            for param in params:
                if 'username' in param.lower() or 'user' in param.lower():
                    param_values.append('"test_user"')
                elif 'password' in param.lower() or 'pass' in param.lower():
                    param_values.append('"test_password"')
                elif 'text' in param.lower() or 'input' in param.lower():
                    param_values.append('"test_input"')
                elif 'email' in param.lower():
                    param_values.append('"test@example.com"')
                elif 'number' in param.lower() or 'count' in param.lower():
                    param_values.append('1')
                elif 'bool' in param.lower() or 'flag' in param.lower():
                    param_values.append('True')
                else:
                    param_values.append(f'"{param}"')
            
            test_code += f"            page.{method_name}({', '.join(param_values)})\n"
        else:
            test_code += f"            page.{method_name}()\n"
        
        test_code += """
        with allure.step("Verify expected behavior"):
            # TODO: Add assertions based on expected behavior
            # Example: assert page.is_element_visible(locator)
            pass
"""
        
        return test_code
    
    def generate_test_class(self, class_name: str = None, include_all_methods: bool = True) -> str:
        """
        Generate a complete test class for the Page Object
        
        Args:
            class_name: Name for the test class (defaults to Test{PageClass})
            include_all_methods: Whether to generate tests for all methods
            
        Returns:
            Generated test class code as string
        """
        if not class_name:
            class_name = f"Test{self.class_name.replace('Page', '')}"
        
        # Generate imports
        test_class = f'''"""
Auto-Generated Test Class for {self.class_name}
Generated by PMQE Test Case Generator

This is a skeletal test class. Review and customize as needed.
"""
import pytest
import allure
import logging
from pages.{self.class_name.lower()} import {self.class_name}

logger = logging.getLogger(__name__)


@allure.feature("{self.class_name.replace('Page', '')}")
@allure.epic("Auto-Generated Tests")
class {class_name}:
    """
    Auto-generated test suite for {self.class_name}
    """
'''
        
        # Generate test methods
        if include_all_methods:
            for method in self.methods:
                # Generate positive test
                test_class += self.generate_test_method(method['name'], 'positive')
                # Generate negative test for methods with parameters
                if method['parameters']:
                    test_class += self.generate_test_method(method['name'], 'negative')
        
        return test_class
    
    def save_test_class(self, output_path: str, class_name: str = None):
        """
        Generate and save test class to file
        
        Args:
            output_path: Path to save the generated test file
            class_name: Name for the test class
        """
        test_code = self.generate_test_class(class_name)
        
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(test_code)
        
        logger.info(f"Generated test class saved to: {output_path}")


def generate_tests_for_page(page_class, output_dir: str = "tests/generated"):
    """
    Convenience function to generate tests for a page class
    
    Args:
        page_class: The Page Object class
        output_dir: Directory to save generated tests
    """
    generator = TestCaseGenerator(page_class)
    class_name = f"Test{page_class.__name__.replace('Page', '')}"
    output_path = f"{output_dir}/test_{page_class.__name__.lower()}_generated.py"
    generator.save_test_class(output_path, class_name)
    return output_path


# Example usage
if __name__ == "__main__":
    # Example: Generate tests for LoginPage
    from pages.login_page import LoginPage
    
    print("Generating test cases for LoginPage...")
    generator = TestCaseGenerator(LoginPage)
    
    # Generate individual test method
    print("\n=== Generated Test Method ===")
    print(generator.generate_test_method("login", "positive"))
    
    # Generate complete test class
    print("\n=== Generated Test Class ===")
    test_class_code = generator.generate_test_class()
    print(test_class_code[:500] + "...")  # Print first 500 chars
    
    # Save to file
    output_path = "tests/generated/test_login_generated.py"
    generator.save_test_class(output_path)
    print(f"\nTest class saved to: {output_path}")

