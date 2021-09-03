from selenium import webdriver
import time

# ! LOCATE THE WEBDRIVER AND ENTER THE LINK

# chrome_driver = r"E:\chromedriver\chromedriver.exe"
chrome_driver = r"C:\chromedriver\chromedriver.exe"
driver = webdriver.Chrome(chrome_driver)
driver.get("https://www.tnebnet.org/awp/login;jsessionid=+qAwVwK45he-4Vn7JgltEuYC")

driver.maximize_window()

username = driver.find_element_by_xpath('//*[@id="userName"]')
username.send_keys("sridharpandey")

password = driver.find_element_by_xpath('//*[@id="password"]')
password.send_keys("yemmy1973")

login = driver.find_element_by_xpath(
    '//*[@id="lin"]/table/tbody/tr/td[1]/table/tbody/tr[6]/td/input').click()

time.sleep(1)

add_num = driver.find_element_by_xpath(
    '//*[@id="header1"]/div/table/tbody/tr[3]/td/label/a[7]').click()

region = driver.find_element_by_xpath(
    '//*[@id="form:j_idt111"]/span').click()

# ! SUCCESS
print("Success!")
