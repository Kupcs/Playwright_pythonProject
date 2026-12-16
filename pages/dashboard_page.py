from playwright.sync_api import Page, expect


class DashboardPage:

    def __init__(self, page:Page):
        self.page=page
        self.login_message=page.locator("#usernameDisplay")

    def check_login_message(self, user:str):
        expect(self.login_message).to_have_text(f"Welcome {user}")
