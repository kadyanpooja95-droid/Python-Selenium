import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

#Chrome driver service selenium
#driver = webdriver.Chrome()
service_obj = Service("/Users/pooja/PyCharmMiscProject/chromedriver-win64/chromedriver.exe")

driver = webdriver.Chrome(service=service_obj)

driver.get("https://rahulshettyacademy.com/dropdownsPractise/")

driver.find_element(By. ID,"autosuggest").send_keys("ind")
time.sleep(2)
Countries = driver.find_elements(By.CSS_SELECTOR, "li[class='ui-menu-item'] a")
print(len(Countries))

for country in Countries:
    if country.text == "India":
        country.click()
        break
#print(driver.find_element(By. ID,"autosuggest").text)

print(driver.find_element(By. ID,"autosuggest").get_attribute("value"))

assert driver.find_element(By. ID,"autosuggest").get_attribute("value")) =="india"

