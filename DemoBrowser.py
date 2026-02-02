import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

#Chrome driver service selenium
#driver = webdriver.Chrome()
service_obj = Service("/Users/pooja/PyCharmMiscProject/chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
driver.get("https://www.amazon.in")
driver.maximize_window()
print(driver.title)
print(driver.current_url)
time.sleep(5)
