import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

BASE_URL = "http://localhost:5000"

def test_page_loads(driver, app_server):
    """Проверка загрузки главной страницы"""
    driver.get(BASE_URL)
    assert "Тестовое приложение" in driver.page_source
    assert "Регистрация" in driver.page_source
    assert "Авторизация" in driver.page_source

def test_registration_success(driver, app_server):
    """Тест успешной регистрации"""
    driver.get(BASE_URL)
    
    driver.find_element(By.ID, "reg-username").send_keys("testuser")
    driver.find_element(By.ID, "reg-email").send_keys("test@example.com")
    driver.find_element(By.ID, "reg-password").send_keys("password123")
    
    driver.find_element(By.ID, "register-btn").click()
    
    wait = WebDriverWait(driver, 10)
    message = wait.until(
        EC.presence_of_element_located((By.ID, "reg-message"))
    )
    
    time.sleep(1)
    assert "успешна" in message.text.lower()
    assert "success" in message.get_attribute("class")

def test_registration_short_username(driver, app_server):
    """Тест регистрации с коротким именем"""
    driver.get(BASE_URL)
    
    driver.find_element(By.ID, "reg-username").send_keys("ab")
    driver.find_element(By.ID, "reg-email").send_keys("test@example.com")
    driver.find_element(By.ID, "reg-password").send_keys("password123")
    driver.find_element(By.ID, "register-btn").click()
    
    wait = WebDriverWait(driver, 10)
    message = wait.until(
        EC.presence_of_element_located((By.ID, "reg-message"))
    )
    
    time.sleep(1)
    assert "короткое" in message.text.lower()
    assert "error" in message.get_attribute("class")

def test_registration_invalid_email(driver, app_server):
    """Тест регистрации с некорректным email"""
    driver.get(BASE_URL)
    
    driver.find_element(By.ID, "reg-username").send_keys("testuser2")
    driver.find_element(By.ID, "reg-email").send_keys("invalid-email")
    driver.find_element(By.ID, "reg-password").send_keys("password123")
    driver.find_element(By.ID, "register-btn").click()
    
    wait = WebDriverWait(driver, 10)
    message = wait.until(
        EC.presence_of_element_located((By.ID, "reg-message"))
    )
    
    time.sleep(1)
    assert "email" in message.text.lower()

def test_registration_short_password(driver, app_server):
    """Тест регистрации с коротким паролем"""
    driver.get(BASE_URL)
    
    driver.find_element(By.ID, "reg-username").send_keys("testuser3")
    driver.find_element(By.ID, "reg-email").send_keys("test3@example.com")
    driver.find_element(By.ID, "reg-password").send_keys("12345")
    driver.find_element(By.ID, "register-btn").click()
    
    wait = WebDriverWait(driver, 10)
    message = wait.until(
        EC.presence_of_element_located((By.ID, "reg-message"))
    )
    
    time.sleep(1)
    assert "6 символов" in message.text.lower()

def test_login_success(driver, app_server):
    """Тест успешной авторизации после регистрации"""
    driver.get(BASE_URL)
    
    # Сначала регистрируемся
    driver.find_element(By.ID, "reg-username").send_keys("loginuser")
    driver.find_element(By.ID, "reg-email").send_keys("login@example.com")
    driver.find_element(By.ID, "reg-password").send_keys("password123")
    driver.find_element(By.ID, "register-btn").click()
    time.sleep(2)
    
    # Затем авторизуемся
    driver.find_element(By.ID, "login-username").send_keys("loginuser")
    driver.find_element(By.ID, "login-password").send_keys("password123")
    driver.find_element(By.ID, "login-btn").click()
    
    wait = WebDriverWait(driver, 10)
    message = wait.until(
        EC.presence_of_element_located((By.ID, "login-message"))
    )
    
    time.sleep(1)
    assert "успешна" in message.text.lower()

def test_login_wrong_password(driver, app_server):
    """Тест авторизации с неверным паролем"""
    driver.get(BASE_URL)
    
    # Регистрация
    driver.find_element(By.ID, "reg-username").send_keys("wrongpassuser")
    driver.find_element(By.ID, "reg-email").send_keys("wrong@example.com")
    driver.find_element(By.ID, "reg-password").send_keys("correctpass")
    driver.find_element(By.ID, "register-btn").click()
    time.sleep(2)
    
    # Попытка входа с неверным паролем
    driver.find_element(By.ID, "login-username").send_keys("wrongpassuser")
    driver.find_element(By.ID, "login-password").send_keys("wrongpass")
    driver.find_element(By.ID, "login-btn").click()
    
    wait = WebDriverWait(driver, 10)
    message = wait.until(
        EC.presence_of_element_located((By.ID, "login-message"))
    )
    
    time.sleep(1)
    assert "неверный" in message.text.lower()

def test_login_nonexistent_user(driver, app_server):
    """Тест авторизации несуществующего пользователя"""
    driver.get(BASE_URL)
    
    driver.find_element(By.ID, "login-username").send_keys("nonexistent")
    driver.find_element(By.ID, "login-password").send_keys("password123")
    driver.find_element(By.ID, "login-btn").click()
    
    wait = WebDriverWait(driver, 10)
    message = wait.until(
        EC.presence_of_element_located((By.ID, "login-message"))
    )
    
    time.sleep(1)
    assert "не найден" in message.text.lower()