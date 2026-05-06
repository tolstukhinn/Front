from selenium.webdriver.common.by import By
from data.urls import Urls
from base.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class HomePage(BasePage):

    _PAGE_URL = Urls.HOME_PAGE

    _LOGIN_BUTTON = "//a[@class='header-menu__btn header-menu__btn--secondary header-menu__btn--user-login']"

    _COMPANY_LOGO = "//img[@class='header-menu__logo']"

    def check_logo(self):

        try:

            self.wait.until(EC.visibility_of_element_located((By.XPATH, self._COMPANY_LOGO)))

            return True

        except:

            return False

    def go_to_login_page(self):

        self.wait.until(EC.element_to_be_clickable((By.XPATH, self._LOGIN_BUTTON))).click()


