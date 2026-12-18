from pages.log_in_page import LoginPage
from playwright.sync_api import Page
import allure


@allure.title("test failure")
def test_login_failure(page:Page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("invalid_user", "invalid_password")
    login_page.check_message("Invalid credentials. Please try again.")

