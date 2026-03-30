from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("file:///C:/Users/brandy/Desktop/selenium-crud-app/index.html")

driver.maximize_window()

time.sleep(2)

# enfocar campo usuario
user = driver.find_element(By.ID, "username")
user.click()
user.send_keys("admin")

time.sleep(1)

# enfocar campo password
password = driver.find_element(By.ID, "password")
password.click()
password.send_keys("1234")

time.sleep(1)

# click botón
driver.find_element(By.ID, "loginBtn").click()

# 📸 AQUÍ tomas la captura
driver.save_screenshot("login_exitoso.png")

time.sleep(5)

driver.quit()