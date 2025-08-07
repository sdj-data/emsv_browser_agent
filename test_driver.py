#!/usr/bin/env python3
"""
Test script for Selenium WebDriver initialization with Chrome
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time


def initialize_driver():
    """
    Initialize Selenium WebDriver with Chrome using webdriver-manager.
    Chrome runs in normal mode (not headless) for debugging purposes.
    
    Returns:
        webdriver.Chrome: Initialized Chrome WebDriver instance
    """
    try:
        print("Initializing Chrome WebDriver...")
        
        # Configure Chrome options
        chrome_options = Options()
        
        # Normal mode (not headless) for debugging
        # chrome_options.add_argument("--headless")  # Commented out for debugging
        
        # Additional Chrome options for better performance and compatibility
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1280,720")
        chrome_options.add_argument("--start-maximized")
        
        # Disable notifications and other pop-ups
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--disable-popup-blocking")
        
        # Use WebDriver Manager to automatically manage ChromeDriver
        print("Setting up ChromeDriver with WebDriver Manager...")
        service = Service(ChromeDriverManager().install())
        
        # Initialize the WebDriver
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Set implicit wait time
        driver.implicitly_wait(10)
        
        print("✅ Chrome WebDriver initialized successfully!")
        print(f"Driver session ID: {driver.session_id}")
        
        return driver
        
    except Exception as e:
        print(f"❌ Error initializing WebDriver: {str(e)}")
        return None


def test_google_navigation(driver):
    """
    Test function to navigate to Google and verify the page loads correctly
    
    Args:
        driver: Selenium WebDriver instance
        
    Returns:
        bool: True if test passed, False otherwise
    """
    try:
        print("\nTesting navigation to Google...")
        
        # Navigate to Google
        driver.get("https://google.com")
        
        # Wait for the page to load and check for Google logo or search box
        wait = WebDriverWait(driver, 10)
        
        # Try to find the Google search box
        search_box = wait.until(
            EC.presence_of_element_located((By.NAME, "q"))
        )
        
        # Get page title and URL
        page_title = driver.title
        current_url = driver.current_url
        
        print(f"✅ Successfully navigated to Google!")
        print(f"Page title: {page_title}")
        print(f"Current URL: {current_url}")
        print(f"Search box found: {search_box is not None}")
        
        # Additional verification - check if we can interact with the search box
        search_box.click()
        search_box.send_keys("Selenium WebDriver Test")
        
        print("✅ Successfully interacted with Google search box!")
        
        # Wait a moment to see the interaction
        time.sleep(2)
        
        # Clear the search box
        search_box.clear()
        
        return True
        
    except Exception as e:
        print(f"❌ Error during Google navigation test: {str(e)}")
        return False


def main():
    """Main function to test the WebDriver initialization and Google navigation"""
    
    print("=" * 60)
    print("SELENIUM WEBDRIVER INITIALIZATION TEST")
    print("=" * 60)
    
    # Initialize the WebDriver
    driver = initialize_driver()
    
    if driver is None:
        print("❌ Failed to initialize WebDriver. Exiting.")
        return
    
    try:
        # Test Google navigation
        test_success = test_google_navigation(driver)
        
        if test_success:
            print("\n✅ All tests passed successfully!")
            print("WebDriver is working correctly with Chrome and webdriver-manager.")
        else:
            print("\n❌ Some tests failed.")
        
        # Keep the browser open for a few seconds to observe
        print("\nKeeping browser open for 5 seconds for observation...")
        time.sleep(5)
        
    except KeyboardInterrupt:
        print("\n⚠️ Test interrupted by user.")
        
    finally:
        # Always close the driver
        print("\nClosing WebDriver...")
        driver.quit()
        print("✅ WebDriver closed successfully.")


if __name__ == "__main__":
    main()