#!/usr/bin/env python3
"""
Utility functions for Selenium WebDriver initialization
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def initialize_driver(headless=False, window_size="1280,720"):
    """
    Initialize Selenium WebDriver with Chrome using webdriver-manager.
    
    Args:
        headless (bool): Whether to run Chrome in headless mode. Default is False for debugging.
        window_size (str): Browser window size in format "width,height". Default is "1280,720".
    
    Returns:
        webdriver.Chrome: Initialized Chrome WebDriver instance, or None if initialization fails
    
    Example:
        >>> driver = initialize_driver()
        >>> driver.get("https://google.com")
        >>> driver.quit()
    """
    try:
        print("Initializing Chrome WebDriver...")
        
        # Configure Chrome options
        chrome_options = Options()
        
        # Headless mode option
        if headless:
            chrome_options.add_argument("--headless")
            print("Running in headless mode")
        else:
            print("Running in normal mode (with GUI)")
        
        # Performance and compatibility options
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument(f"--window-size={window_size}")
        
        # UI options
        if not headless:
            chrome_options.add_argument("--start-maximized")
        
        # Disable notifications and pop-ups
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--disable-popup-blocking")
        chrome_options.add_argument("--disable-extensions")
        
        # Privacy and security options
        chrome_options.add_argument("--incognito")
        chrome_options.add_argument("--disable-web-security")
        chrome_options.add_argument("--allow-running-insecure-content")
        
        # Use WebDriver Manager to automatically manage ChromeDriver
        print("Setting up ChromeDriver with WebDriver Manager...")
        service = Service(ChromeDriverManager().install())
        
        # Initialize the WebDriver
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Set timeouts
        driver.implicitly_wait(10)  # Wait up to 10 seconds for elements to appear
        driver.set_page_load_timeout(30)  # Wait up to 30 seconds for page to load
        
        print("✅ Chrome WebDriver initialized successfully!")
        print(f"Driver session ID: {driver.session_id}")
        
        return driver
        
    except Exception as e:
        print(f"❌ Error initializing WebDriver: {str(e)}")
        print("Make sure Chrome browser is installed on your system.")
        return None


def close_driver(driver):
    """
    Safely close the WebDriver
    
    Args:
        driver: Selenium WebDriver instance
    """
    if driver:
        try:
            driver.quit()
            print("✅ WebDriver closed successfully.")
        except Exception as e:
            print(f"⚠️ Warning while closing driver: {str(e)}")
    else:
        print("⚠️ No driver to close.")


# Example usage and test function
def test_driver_initialization():
    """Test function to verify driver initialization works correctly"""
    
    print("Testing WebDriver initialization...")
    
    # Initialize driver
    driver = initialize_driver(headless=False)
    
    if driver is None:
        print("❌ Driver initialization failed!")
        return False
    
    try:
        # Test navigation to Google
        print("Testing navigation to Google...")
        driver.get("https://google.com")
        
        # Verify page loaded
        if "Google" in driver.title:
            print(f"✅ Successfully loaded Google! Page title: {driver.title}")
            return True
        else:
            print(f"❌ Unexpected page title: {driver.title}")
            return False
            
    except Exception as e:
        print(f"❌ Error during test: {str(e)}")
        return False
        
    finally:
        close_driver(driver)


if __name__ == "__main__":
    # Run test when script is executed directly
    success = test_driver_initialization()
    if success:
        print("\n🎉 Driver initialization test completed successfully!")
    else:
        print("\n💥 Driver initialization test failed!")