import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

#Chrome driver service selenium
#driver = webdriver.Chrome()
service_obj = Service("/Users/pooja/PyCharmMiscProject/chromedriver-win64/chromedriver.exe")

driver = webdriver.Chrome(service=service_obj)


driver.get("https://rahulshettyacademy.com/AutomationPractice/")
checkboxes= driver.find_elements(By.XPATH ,"//input[@type='checkbox']")


print(len(checkboxes))

for checkbox in checkboxes:
   if  checkbox.get_attribute("value") == "option2":
       checkbox. click()
       assert checkbox.is_selected()


