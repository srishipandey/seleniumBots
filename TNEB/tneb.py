from selenium import webdriver
import time

# ! LOCATE THE WEBDRIVER AND ENTER THE LINK

chrome_driver = r"C:\Program Files\chromedriver\chromedriver.exe"
driver = webdriver.Chrome(chrome_driver)
driver.implicitly_wait(30)
driver.get("https://www.tnebnet.org/atm/login")

driver.maximize_window()

username = driver.find_element_by_xpath('//*[@id="userName"]')
username.send_keys("sridharpandey")

password = driver.find_element_by_xpath('//*[@id="password"]')
password.send_keys("yemmy1973")

login = driver.find_element_by_xpath(
    '//*[@id="lin"]/table/tbody/tr/td[1]/table/tbody/tr[6]/td/input').click()
