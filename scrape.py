from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import csv

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/")

time.sleep(3)

items = driver.find_elements(By.CSS_SELECTOR, ".w3-bar-item.w3-button")

data = []

for item in items:
    text = item.text.strip()
    link = item.get_attribute("href")
    if text:
        data.append([text, link])

with open("resultado_com_links.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Texto", "Link"])
    writer.writerows(data)

print("Arquivo 'resultado_com_links.csv' gerado!")

driver.quit()
