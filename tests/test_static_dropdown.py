from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager

# Setup WebDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # Open the webpage with the static dropdown
    driver.get('https://example.com/page-with-dropdown')

    # Locate the dropdown element by its ID
    dropdown_element = driver.find_element('id', 'dropdown_id')

    # Create Select object
    select = Select(dropdown_element)

    # Select option by visible text
    select.select_by_visible_text('Option 1')

    # Verify the selected option
    selected_option = select.first_selected_option
    assert selected_option.text == 'Option 1'

    print("Test Passed: Dropdown option selected correctly!")

except Exception as e:
    print("Test Failed:", e)

finally:
    driver.quit()
