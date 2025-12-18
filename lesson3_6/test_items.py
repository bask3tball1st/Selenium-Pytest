from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

def test_button_display(browser):
        link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
        browser.get(link)
        time.sleep(30)       # Для критерия №2
        buttonAddToCart = WebDriverWait(browser, 30).until(
            EC.visibility_of_element_located((By.XPATH, "//button[@type='submit']"))
        )
        assert buttonAddToCart.is_displayed(), \
            f"Нет кнопки добавления в корзину!"
        