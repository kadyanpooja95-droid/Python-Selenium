import time
from sys import executable

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("start-maximized")
chrome_options.add_argument("headless")
chrome_options.add_argument("__ignore-certificate-errors")


driver = webdriver.Chrome(options=chrome_options)
service_obj = Service("/Users/pooja/PyCharmMiscProject/chromedriver-win64/chromedriver.exe")
driver.get("https://rahulshettyacademy.com/angularpractice")
driver = webdriver.Chrome(service=service_obj)
print(driver.title)