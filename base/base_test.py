from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage
from pages.profile_page import ProfilePage
from pages.download_page import DownloadPage


class BaseTest:

    def setup_method(self):

        self.home_page = HomePage(self.driver)
        self.login_page = LoginPage(self.driver)
        self.registration_page = RegistrationPage(self.driver)
        self.profile_page = ProfilePage(self.driver)
        self.download_page = DownloadPage(self.driver)
