from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Create a Service object with the ChromeDriver path from webdriver_manager
service = Service(ChromeDriverManager().install())

# Pass the service object to the Chrome WebDriver
driver = webdriver.Chrome(service=service)

try:
    driver.get('https://www.example.com')
    assert "Example Domain" in driver.title
    print("Test Passed!")
except Exception as e:
    print("Test Failed:", e)
finally:
    driver.quit()
