import allure
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@allure.title("Login Flow Test")
@allure.description("Verify that user can login and reach dashboard")
def test_login_flow():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 15)

    try:
        driver.get("https://tichi-app-webapp-stage.web.app/login")

        email_box = wait.until(EC.presence_of_element_located((By.ID, "email")))
        email_box.clear()
        email_box.send_keys("23csa04@karpagamtech.ac.in")

        driver.find_element(By.XPATH, "//button[@type='submit']").click()

        password_box = wait.until(EC.presence_of_element_located((By.ID, "password")))
        password_box.clear()
        password_box.send_keys("Abinaya@2006")

        driver.find_element(By.XPATH, "//button[@type='submit']").click()

        dashboard_element = wait.until(
            EC.presence_of_element_located((By.XPATH, "//h1[contains(text(),'Welcome to Tichi App')]"))
        )

        # Attach screenshot to Allure
        allure.attach(
            driver.get_screenshot_as_png(),
            name="Dashboard Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    finally:
        driver.quit()