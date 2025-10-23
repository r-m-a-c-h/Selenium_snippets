from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    driver.get("https://example.com/page-with-dynamic-dropdown")

    # Type to trigger the dynamic dropdown
    input_box = driver.find_element(By.ID, "dynamicDropdownInput")
    input_box.send_keys("Opt")

    # Wait until dropdown options are visible
    wait = WebDriverWait(driver, 10)
    options = wait.until(EC.visibility_of_all_elements_located((By.CSS_SELECTOR, ".dropdown-options > li")))

    # Loop through options and click the one with desired text
    for option in options:
        if option.text == "Option 1":
            option.click()
            break

    # Verify selection (depends on application, for example the input value)
    selected_value = input_box.get_attribute("value")
    assert selected_value == "Option 1"

    print("Dynamic dropdown test passed!")

except Exception as e:
    print("Test failed:", e)

finally:
    driver.quit()
