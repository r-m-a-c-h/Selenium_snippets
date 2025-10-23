from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    driver.get('https://www.example.com')

    # Verify page title contains "Example"
    assert "Example" in driver.title

    # Click a button by ID
    button = driver.find_element(By.ID, 'start-button')
    button.click()

    print("Functional test passed!")

except Exception as e:
    print("Test failed:", e)

finally:
    driver.quit()
