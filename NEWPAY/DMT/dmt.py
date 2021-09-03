from selenium import webdriver
import time
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.common.keys import Keys

# ! LOCATE THE WEBDRIVER AND ENTER THE LINK

# chrome_driver = r"E:\chromedriver\chromedriver.exe"
chrome_driver = r"C:\chromedriver\chromedriver.exe"
driver = webdriver.Chrome(chrome_driver)
driver.get("https://newpay.co.in/login.php")

driver.maximize_window()

# ! USERNAME
user_name = driver.find_element_by_xpath('//*[@id="userid"]')
user_name.send_keys("RT1760")

# ! PASSWORD
password = driver.find_element_by_xpath('//*[@id="password"]')
password.send_keys("Sridhar1973#")

# ! CLICK LOGIN
login_btn = driver.find_element_by_xpath('//*[@id="loginSubmit"]/button')
login_btn.click()

# ! WAIT FOR POPUP
time.sleep(2)

# ! ENTER PIN
pin = driver.find_element_by_xpath('/html/body/div[3]/fieldset/input')
pin.send_keys("1234")

# ! PRESS OK
ok_btn = driver.find_element_by_xpath('/html/body/div[3]/div[7]/div/button')
ok_btn.click()

# ! WAIT TO LOG IN
time.sleep(2)

# # ! CLOSE THE POPUP
# action = ActionChains(driver)
# action.click(driver.find_element_by_xpath(
#     '//*[@id="notificationModal0"]/div/div/div[1]/button')).perform()

# ! CLICK DMT BTN (MAIN)
dmt_btn = driver.find_element_by_xpath(
    '//*[@id="dashboardArea"]/div/div[2]/div[4]/a')
dmt_btn.click()

# ! CLICK ON INPUT
click_mobile_input = driver.find_element_by_xpath(
    '/html/body/div/div[1]/div[2]/div/div/div/div/form/div[1]/div/div/input')
click_mobile_input.click()

# ! SUCCESS
print("Success!")
