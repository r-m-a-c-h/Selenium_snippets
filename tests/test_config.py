from selenium_config import SeleniumConfig 

config = SeleniumConfig()
driver = config.get_driver()

try:
    driver.get(config.base_url)  #
    assert "Example Domain" in driver.title

    print("Test passed!")

except Exception as e:
    print("Test failed:", e)

finally:
    driver.quit()
