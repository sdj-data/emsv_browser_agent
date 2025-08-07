# Python Web Scraper Project

A Python web scraping project using Selenium, Pandas, and WebDriver Manager.

## Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd emsv_browser_agent
   ```

2. **Create and activate the virtual environment:**
   ```bash
   # Create virtual environment
   python3 -m venv scraper-env
   
   # Activate virtual environment
   # On macOS/Linux:
   source scraper-env/bin/activate
   
   # On Windows:
   # scraper-env\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Project Structure

```
emsv_browser_agent/
├── scraper-env/          # Virtual environment
├── scraper.py           # Main scraper script
├── requirements.txt     # Python dependencies
├── keywords.csv         # Sample data file
└── README.md           # This file
```

## Usage

### Basic Usage

1. **Activate the virtual environment:**
   ```bash
   source scraper-env/bin/activate
   ```

2. **Run the example scraper:**
   ```bash
   python scraper.py
   ```

### Customizing the Scraper

The `WebScraper` class in `scraper.py` provides a flexible foundation for web scraping:

```python
from scraper import WebScraper

# Create scraper instance
scraper = WebScraper(headless=True)  # Set headless=False to see browser

# Scrape a single page
result = scraper.scrape_page("https://example.com")

# Scrape multiple pages
urls = ["https://example1.com", "https://example2.com"]
results = scraper.scrape_multiple_pages(urls)

# Save results to CSV
scraper.save_to_csv(results, "my_data.csv")

# Always close the driver when done
scraper.close_driver()
```

### Key Features

- **Automatic WebDriver Management**: Uses `webdriver-manager` to automatically download and manage ChromeDriver
- **Flexible Configuration**: Supports headless and headed modes
- **Error Handling**: Includes basic error handling for robust scraping
- **Data Export**: Built-in CSV export using Pandas
- **Respectful Scraping**: Includes delays between requests

## Dependencies

- **selenium**: Web automation framework for browser control
- **pandas**: Data manipulation and analysis library
- **webdriver-manager**: Automatic webdriver management

## Notes

- The scraper uses Chrome by default. Make sure you have Chrome installed on your system.
- The `webdriver-manager` package will automatically download the appropriate ChromeDriver version.
- Always be respectful when scraping websites - check robots.txt and terms of service.
- Consider adding delays between requests to avoid overwhelming target servers.

## Troubleshooting

1. **Chrome not found**: Install Google Chrome browser
2. **Permission denied**: Make sure you have write permissions in the project directory
3. **SSL errors**: Try adding `--ignore-ssl-errors` to Chrome options if needed
4. **Memory issues**: Use headless mode for better performance with `headless=True`

## Next Steps

- Customize the `scrape_page()` method for your specific scraping needs
- Add more sophisticated data processing with Pandas
- Implement data storage options (JSON, database, etc.)
- Add logging for better debugging
- Implement retry logic for failed requests