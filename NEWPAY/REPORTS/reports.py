from selenium import webdriver
import time
from datetime import date
# from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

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

# ! LEFT SIDE REPORT DROPDOWN
report_dropdown = driver.find_element_by_xpath(
    '/html/body/div/aside/div/nav/ul/li[3]/a')
report_dropdown.click()

# ! WAIT FOR THE DROPDOWN
time.sleep(2)

# ! CLICK ALL REPORTS BTN
all_reports_btn = driver.find_element_by_xpath(
    '/html/body/div[1]/aside/div/nav/ul/li[3]/ul/li[2]/a')
all_reports_btn.click()

# ! CLICK DMT BTN
dmt_btn = driver.find_element_by_xpath('//*[@id="service"]/option[3]')
dmt_btn.click()

# ! GET VALUE OF "DATE TO"
date_to = driver.find_element_by_xpath(
    '//*[@id="datepicker2"]').get_attribute('value')

# ! PASTE "DATE TO" VALUE TO "DATE FORM"
date_from = driver.find_element_by_xpath('//*[@id="datepicker1"]')
date_from.send_keys(Keys.CONTROL, 'a')
date_from.send_keys(Keys.BACKSPACE)
date_from.send_keys(date_to)

# ! SELECT SUCCESS
success = driver.find_element_by_xpath('//*[@id="status_field"]/option[3]')
success.click()

# ! CLICK ON FILTER
filter_btn = driver.find_element_by_xpath(
    '/html/body/div[1]/div[1]/div[2]/div/div/div/div/div[1]/form/div[11]/button')
filter_btn.click()


# ! CLICK ON EXCEL
excel_btn = driver.find_element_by_xpath(
    '//*[@id="example1_wrapper"]/div[1]/div[1]/div/button[2]')
excel_btn.click()

# ! SUCCESS
print("Success!")
