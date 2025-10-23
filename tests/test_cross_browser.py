# Reruirest Chrome & Firefox

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager

browsers = {
    'chrome': webdriver.Chrome(service=Service(ChromeDriverManager().install())),
    'firefox': webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
}

for name, driver in browsers.items():
    try:
        driver.get('https://www.example.com')
        assert "Example Domain" in driver.title
        print(f"{name} test passed")
    except Exception as e:
        print(f"{name} test failed: {e}")
    finally:
        driver.quit()
