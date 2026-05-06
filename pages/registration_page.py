from selenium.webdriver.common.by import By
from data.urls import Urls
from base.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC



class RegistrationPage(BasePage):

    _PAGE_URL = Urls.REGISTRATION_PAGE

    _ID_FIELD = "//input[@id='person-reg-login']"

    _PASSWORD_FIELD = "//input[@id='person-reg-password']"

    _EMAIL_FIELD = "//input[@id='person-reg-email']"

    _NAME_FIELD = "//input[@id='person-reg-full_name']"

    _CHECKBOX1 = "//label[@for='person-reg-privacy_policy']"

    _CHECKBOX2 = "//label[@for='person-reg-personal_data_processing_consent_checkbox']"

    _REGISTRATION_CONFIRM_BUTTON = "//input[@class='waves-button-input']"

    def registration(self, trueconf_id, password, email, full_name):

        self.wait.until(EC.element_to_be_clickable((By.XPATH, self._ID_FIELD))).send_keys(trueconf_id)
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self._PASSWORD_FIELD))).send_keys(password)
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self._EMAIL_FIELD))).send_keys(email)
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self._NAME_FIELD))).send_keys(full_name)

        checkbox1 = self.wait.until(EC.presence_of_element_located((By.XPATH, self._CHECKBOX1)))
        self.driver.execute_script("arguments[0].click();", checkbox1)

        checkbox2 = self.wait.until(EC.presence_of_element_located((By.XPATH, self._CHECKBOX2)))
        self.driver.execute_script("arguments[0].click();", checkbox2)

        self.wait.until(EC.element_to_be_clickable((By.XPATH, self._REGISTRATION_CONFIRM_BUTTON))).click()
        self.wait.until(EC.url_to_be(Urls.PROFILE_PAGE))





