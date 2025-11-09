from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

options = Options()
#options.add_argument("--headless")  
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

service = Service(ChromeDriverManager().install())

driver = webdriver.Chrome(service=service, options=options)

try:
    driver.get("https://pracuj.pl")
    time.sleep(2)
    button1 = driver.find_element(By.XPATH, "//button[text()='Akceptuj wszystkie']")
    button1.click()
    print("Tytuł strony:", driver.title)
    button = driver.find_element(By.CLASS_NAME, "core_lu3099d")
    button.click()
    time.sleep(2)
finally:
    driver.quit()