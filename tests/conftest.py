import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import subprocess
import time
import os
import sys

@pytest.fixture(scope="session")
def app_server():
    """Запуск Flask-приложения перед тестами"""
    env = os.environ.copy()
    env['FLASK_ENV'] = 'testing'
    
    # Запускаем сервер как подпроцесс
    process = subprocess.Popen(
        [sys.executable, 'app/main.py'],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    time.sleep(3)  # Ждем запуска сервера
    
    yield process
    
    process.terminate()
    process.wait()

@pytest.fixture(scope="function")
def driver():
    """Настройка WebDriver для каждого теста"""
    options = Options()
    # Если хочешь видеть браузер своими глазами, закомментируй строку ниже:
    options.add_argument('--headless') 
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    
    yield driver
    
    driver.quit()