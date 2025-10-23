import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class SeleniumConfig:
    def __init__(self):
        self.base_url = os.getenv('BASE_URL', 'https://example.com')

    def get_driver(self):
        options = Options()
        if os.getenv('HEADLESS', 'false').lower() == 'true':
            options.add_argument("--headless")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-extensions")

        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        driver.implicitly_wait(10)
        driver.set_page_load_timeout(30)
        return driver
