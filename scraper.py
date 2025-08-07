#!/usr/bin/env python3
"""
Web Scraper using Selenium and Pandas
A basic template for web scraping projects
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
from typing import List, Dict, Any


class WebScraper:
    """A basic web scraper class using Selenium"""
    
    def __init__(self, headless: bool = False):
        """
        Initialize the web scraper
        
        Args:
            headless (bool): Whether to run the browser in headless mode
        """
        self.headless = headless
        self.driver = None
        
    def setup_driver(self):
        """Set up the Chrome webdriver with WebDriver Manager"""
        chrome_options = webdriver.ChromeOptions()
        
        if self.headless:
            chrome_options.add_argument("--headless")
        
        # Additional Chrome options for better performance and compatibility
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        
        # Use WebDriver Manager to automatically manage ChromeDriver
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Set implicit wait
        self.driver.implicitly_wait(10)
        
    def close_driver(self):
        """Close the webdriver"""
        if self.driver:
            self.driver.quit()
            
    def scrape_page(self, url: str) -> Dict[str, Any]:
        """
        Scrape a single page (template method - customize for your needs)
        
        Args:
            url (str): The URL to scrape
            
        Returns:
            Dict[str, Any]: Scraped data
        """
        if not self.driver:
            self.setup_driver()
            
        try:
            # Navigate to the page
            self.driver.get(url)
            
            # Wait for page to load
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            # Example scraping - customize this for your specific needs
            title = self.driver.title
            current_url = self.driver.current_url
            
            # Example: Get all links on the page
            links = self.driver.find_elements(By.TAG_NAME, "a")
            link_data = [{"text": link.text, "href": link.get_attribute("href")} 
                        for link in links if link.get_attribute("href")]
            
            return {
                "url": current_url,
                "title": title,
                "links": link_data,
                "timestamp": time.time()
            }
            
        except Exception as e:
            print(f"Error scraping {url}: {str(e)}")
            return {"url": url, "error": str(e), "timestamp": time.time()}
    
    def scrape_multiple_pages(self, urls: List[str]) -> List[Dict[str, Any]]:
        """
        Scrape multiple pages
        
        Args:
            urls (List[str]): List of URLs to scrape
            
        Returns:
            List[Dict[str, Any]]: List of scraped data
        """
        results = []
        
        for url in urls:
            print(f"Scraping: {url}")
            result = self.scrape_page(url)
            results.append(result)
            
            # Add delay between requests to be respectful
            time.sleep(1)
            
        return results
    
    def save_to_csv(self, data: List[Dict[str, Any]], filename: str = "scraped_data.csv"):
        """
        Save scraped data to CSV using pandas
        
        Args:
            data (List[Dict[str, Any]]): Data to save
            filename (str): Output filename
        """
        try:
            # Convert to DataFrame
            df = pd.DataFrame(data)
            
            # Save to CSV
            df.to_csv(filename, index=False)
            print(f"Data saved to {filename}")
            
        except Exception as e:
            print(f"Error saving to CSV: {str(e)}")


def main():
    """Example usage of the WebScraper"""
    
    # Example URLs to scrape (replace with your target URLs)
    urls = [
        "https://httpbin.org/html",
        "https://httpbin.org/json",
    ]
    
    # Create scraper instance
    scraper = WebScraper(headless=False)  # Set to True for headless mode
    
    try:
        # Scrape the pages
        results = scraper.scrape_multiple_pages(urls)
        
        # Save results to CSV
        scraper.save_to_csv(results, "example_scrape_results.csv")
        
        # Print summary
        print(f"\nScraping completed! Processed {len(results)} pages.")
        
    finally:
        # Always close the driver
        scraper.close_driver()


if __name__ == "__main__":
    main()