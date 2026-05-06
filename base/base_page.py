import allure
import requests
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):

        self.driver: WebDriver = driver

        self.wait = WebDriverWait(self.driver, 10, poll_frequency=1)


    def open(self):

        self.driver.get(self._PAGE_URL)

    def assert_opened(self):

        self.wait.until(EC.url_to_be(self._PAGE_URL))

    def check_status_code(self) -> bool:

            response = requests.get(self._PAGE_URL)

            return response.status_code == 200