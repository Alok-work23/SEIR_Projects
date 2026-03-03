from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import sys

url_input = sys.argv[1]
if not url_input.startswith("http"):
    url_input = "https://" + url_input

driver = webdriver.Chrome()

driver.get(url_input)
time.sleep(5)

title = driver.title
print("Web Page Title :- ", title)
time.sleep(5)

body_text = driver.find_element(By.TAG_NAME, "body").text
print("Body Text :-", body_text)
time.sleep(5)

links = driver.find_elements(By.TAG_NAME, "a")

for link in links:
    href = link.get_attribute("href")
    if href:
        print(href)


driver.close()