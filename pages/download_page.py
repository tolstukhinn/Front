from selenium.webdriver.common.by import By
from data.urls import Urls
from base.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class DownloadPage(BasePage):

    _DOWNLOAD_OPTIONS = "//a[@class='ui-tab']"

    _BROWSERS = "//span[contains(text(), 'Браузеры')]"

    _WINDOWS = "//span[contains(text(), 'Windows')]"

    _LINUX = "//span[contains(text(), 'Linux')]"

    _MACOS = "//span[contains(text(), 'macOS')]"

    _ANDROID = "//span[contains(text(), 'Android')]"

    _IOS = "//span[contains(text(), 'iOS')]"

    _AVRORA = "//span[contains(text(), 'Аврора')]"

    def get_download_options_count(self) -> int:

        options = self.wait.until(EC.presence_of_all_elements_located((By.XPATH, self._DOWNLOAD_OPTIONS)))

        return len(options)

    def check_all_options_exist(self) -> bool:

        try:

            self.wait.until(EC.visibility_of_element_located((By.XPATH, self._BROWSERS)))

            self.wait.until(EC.visibility_of_element_located((By.XPATH, self._WINDOWS)))

            self.wait.until(EC.visibility_of_element_located((By.XPATH, self._LINUX)))

            self.wait.until(EC.visibility_of_element_located((By.XPATH, self._MACOS)))

            self.wait.until(EC.visibility_of_element_located((By.XPATH, self._ANDROID)))

            self.wait.until(EC.visibility_of_element_located((By.XPATH, self._IOS)))

            self.wait.until(EC.visibility_of_element_located((By.XPATH, self._AVRORA)))

            return True

        except:

            return False


