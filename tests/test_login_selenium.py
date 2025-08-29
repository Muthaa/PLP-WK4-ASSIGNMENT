import os
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

ROOT = Path(__file__).resolve().parent
LOGIN_HTML = (ROOT / "login.html").as_uri()  # file:// URL

def make_driver():
    options = Options()
    if os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,800")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    return driver

def test_valid_login():
    d = make_driver()
    try:
        d.get(LOGIN_HTML)
        d.find_element(By.ID, "username").send_keys("admin")
        d.find_element(By.ID, "password").send_keys("password123")
        d.find_element(By.ID, "submit").click()
        assert "Welcome, admin!" in d.page_source
    finally:
        d.quit()

def test_invalid_login():
    d = make_driver()
    try:
        d.get(LOGIN_HTML)
        d.find_element(By.ID, "username").send_keys("wrong")
        d.find_element(By.ID, "password").send_keys("nope")
        d.find_element(By.ID, "submit").click()
        assert "Invalid credentials" in d.page_source
    finally:
        d.quit()
