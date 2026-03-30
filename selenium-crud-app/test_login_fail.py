from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login_fail():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("file:///C:/Users/brandy/Desktop/selenium-crud-app/index.html")

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("wrong123")
    driver.find_element(By.ID, "loginBtn").click()

    wait = WebDriverWait(driver, 10)

    # esperar alerta
    alert = wait.until(EC.alert_is_present())

    print(alert.text)

    alert.accept()  # 🔥 PRIMERO cerrar

    driver.save_screenshot("login_fallido.png")  # 🔥 DESPUÉS screenshot

    driver.quit()