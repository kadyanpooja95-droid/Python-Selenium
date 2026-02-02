import time
from pkgutil import extend_path

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

#Chrome driver service selenium
#driver = webdriver.Chrome()
service_obj = Service("/Users/pooja/PyCharmMiscProject/chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
driver.get("https://rahulshettyacademy.com/angularpractice/")
#//a[contains(@herf*,'shop']
#driver.find_element(By.CSS_SELECTOR,"a[href*=shop']").click ()
driver.find_element(By.CSS_SELECTOR, "a[href*='shop']").click()

products = driver.find_elements(By.XPATH, "//div[@class='card h-100']")

for product in products :
   productName = product.find_element(By.XPATH,"//div/h4/a").text
   if productName == "Blackberry":
        product.find_element(By.XPATH,"a[class*=btn-primary").click()