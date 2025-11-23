import time
from selenium import webdriver
def loginAndCheck(username, password):
    driver = webdriver.Chrome() # Initialize Chrome WebDriver
    driver.implicitly_wait(10) # wait up to 10 seconds for elements to appear
    driver.get("http://127.0.0.1/mgr/sign.html") # Navigate to login page
    if username is not None:
        driver.find_element_by_id("username").send_keys(username) # Enter username
    if password is not None:
        driver.find_element_by_id("password").send_keys(password) # Enter password

    driver.find_element_by_css_selector("button[type='submit']").click() # Click login button
    time.sleep(2) # Wait for response
    alert_text = driver.switch_to.alert.text # Get alert text
    print(f"Alert text: {alert_text}")
    driver.quit() # Close the browser

    return alert_text