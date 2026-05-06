from base.base_test import BaseTest
from faker import Faker
import time



class TestFlow(BaseTest):

    def test_flow(self):
        fake = Faker()
        trueconf_id = fake.user_name()
        email = fake.email()
        full_name = fake.first_name()
        password = fake.password()
        self.home_page.open()
        assert self.home_page.check_logo()
        self.home_page.assert_opened()
        assert self.home_page.check_status_code()
        self.home_page.go_to_login_page()
        self.login_page.go_to_registration_page()
        self.registration_page.registration(trueconf_id, password, email, full_name)
        self.profile_page.logout()
        self.home_page.go_to_login_page()
        self.login_page.login(password)
        self.profile_page.go_to_download_page()
        assert self.download_page.get_download_options_count() == 7
        assert self.download_page.check_all_options_exist()
