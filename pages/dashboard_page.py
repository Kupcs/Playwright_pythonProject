from playwright.sync_api import Page, expect
import allure


class DashboardPage:

    def __init__(self, page:Page):
        self.page=page
        self.login_message=page.locator("#usernameDisplay")

    def check_login_message(self, user:str):
        with allure.step("Проверяю приветственное сообщение"):
         expect(self.login_message).to_have_text(f"Welcome {user}")
        allure.attach(
            self.login_message.screenshot(),
            name="Screen shot to locator log in message"
        )

