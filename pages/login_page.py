import time
from selenium.webdriver.common.by import By
from data.urls import Urls
from base.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class LoginPage(BasePage):

    _PAGE_URL = Urls.LOGIN_PAGE

    _REGISTRATION_BUTTON = "//a[@href='https://trueconf.ru/products/online/registration-standard.html']"

    _PASSWORD_FIELD = "//input[@id='form-password']"

    _LOGIN_BUTTON = "//button[@type='submit']"

    def go_to_registration_page(self):

        self.wait.until(EC.element_to_be_clickable((By.XPATH, self._REGISTRATION_BUTTON))).click()

    def login(self, password):

        self.wait.until(EC.element_to_be_clickable((By.XPATH, self._PASSWORD_FIELD))).send_keys(password)
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self._LOGIN_BUTTON))).click()
        time.sleep(1)
