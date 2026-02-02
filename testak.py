import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

# Chrome driver service selenium
# driver = webdriver.Chrome()
browserSortedVeggies = []
service_obj = Service("/Users/pooja/PyCharmMiscProject/chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.implicitly_wait(10)

#driver.find_element((By.CSS_SELECTOR,"search-keyword").send_keys("at")
driver.find_element(By.CSS_SELECTOR,".search-keyword").send_keys("at")
Outputs = driver.find_elements(By.XPATH,"//div[@class='products']/div")
count=len(Outputs)
print(count)
for result in Outputs:
    result.find_element(By.XPATH,"div/button").click()
driver.find_element(By.CSS_SELECTOR,"img[alt='Cart']").click()

