import time
import subprocess

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


subprocess.run(
    ["adb", "shell", "monkey", "-p", "com.adidas.app", "-c", "android.intent.category.LAUNCHER", "1"],
    capture_output=True
)

time.sleep(4)


options = UiAutomator2Options()
options.device_name = "emulator-5554"
options.automation_name = "UiAutomator2"
options.no_reset = True
options.new_command_timeout = 300

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
wait = WebDriverWait(driver, 25)

try:

    try:
        wait.until(EC.element_to_be_clickable((
            AppiumBy.ID,
            "com.android.permissioncontroller:id/permission_allow_button"
        ))).click()
    except:
        pass


    wait.until(EC.element_to_be_clickable((
        AppiumBy.XPATH,
        "//android.widget.TextView[@resource-id='main_category_cell_flex_text;main_category_cell_flex_flex-1;main_category_cell_flex_text-1']"
    ))).click()


    wait.until(EC.element_to_be_clickable((
        AppiumBy.XPATH,
        "//android.widget.TextView[@text='SNEAKERS']"
    ))).click()


    wait.until(EC.element_to_be_clickable((
        AppiumBy.XPATH,
        "//android.widget.TextView[@resource-id='product_name' and @text='PUIG SAMBA shoes']"
    ))).click()


    driver.find_element(
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiScrollable(new UiSelector().scrollable(true))'
        '.scrollIntoView(new UiSelector().text("ADD TO BAG"))'
    )

    wait.until(EC.element_to_be_clickable((
        AppiumBy.XPATH,
        "//*[@text='ADD TO BAG']"
    ))).click()


    wait.until(EC.element_to_be_clickable((
        AppiumBy.XPATH,
        "//*[@text='VIEW BAG']"
    ))).click()


    wait.until(EC.element_to_be_clickable((
        AppiumBy.XPATH,
        "//*[@text='CHECKOUT']"
    ))).click()

    print("Adidas flow automated successfully")

except Exception as e:
    print(f"Test Failed: {e}")
    driver.save_screenshot("adidas_error.png")

finally:
    driver.quit()
