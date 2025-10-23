from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

test_data = ['input1', 'input2', 'input3']

for item in test_data:
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    try:
        driver.get('https://www.example.com/form')

        input_field = driver.find_element(By.ID, 'text-input')
        input_field.send_keys(item)

        submit_button = driver.find_element(By.ID, 'submit')
        submit_button.click()

        # Add assertions here depending on expected outcome

        print(f"Test passed for input: {item}")

    except Exception as e:
        print(f"Test failed for input {item}: {e}")

    finally:
        driver.quit()
