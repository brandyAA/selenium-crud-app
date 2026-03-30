from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_eliminar_usuario():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("file:///C:/Users/brandy/Desktop/selenium-crud-app/index.html")

    # login
    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("1234")
    driver.find_element(By.ID, "loginBtn").click()

    wait = WebDriverWait(driver, 10)

    # 🔥 esperar que cargue dashboard
    wait.until(EC.presence_of_element_located((By.ID, "list")))

    # crear usuario
    driver.find_element(By.ID, "name").send_keys("EliminarTest")
    driver.find_element(By.ID, "addBtn").click()

    # eliminar usuario
    wait.until(EC.element_to_be_clickable((By.XPATH, "//ul/li/button"))).click()

    driver.save_screenshot("delete_ok.png")

    driver.quit()