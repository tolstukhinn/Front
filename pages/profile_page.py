from selenium.webdriver.common.by import By
from data.urls import Urls
from base.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class ProfilePage(BasePage):

    _PAGE_URL = Urls.PROFILE_PAGE

    _HEADER_MENU_BUTTON = "//button[@class='header-menu__btn header-menu__btn--secondary header-menu__btn--user-area']"

    _LOGOUT_BUTTON = "//a[@class='header-menu__btn header-menu__btn--user-logout']"

    _DOWNLOAD_BUTTON = "//button[@class='header-menu__btn header-menu__btn--secondary header-menu__btn--download']"

    _DOWNLOAD_BUTTON_2 = "//div[@class='header-menu__btn header-menu__btn--size-sm header-menu__btn--theme-solid-1']//span[contains(text(), 'Скачать')]"

    def logout(self):

        self.wait.until(EC.element_to_be_clickable((By.XPATH, self._HEADER_MENU_BUTTON))).click()

        self.wait.until(EC.element_to_be_clickable((By.XPATH, self._LOGOUT_BUTTON))).click()

    def go_to_download_page(self):

        self.wait.until(EC.element_to_be_clickable((By.XPATH, self._DOWNLOAD_BUTTON))).click()

        download_btn = self.wait.until(EC.presence_of_element_located((By.XPATH, self._DOWNLOAD_BUTTON_2)))
        self.driver.execute_script("arguments[0].click();", download_btn)

