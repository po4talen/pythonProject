from playwright.sync_api import Page

class Login:
    def __init__(self,page:Page):
        self.page = page
        self.USERNAME_INPUT = page.locator("input[name='username']")
        self.PASSWORD_INPUT = page.locator("input[name='password']")
        self.LOGIN_BUTTON = page.locator("button[type='submit']")
        self.SUCCESS_MSG = page.locator("#flash")


    def open(self, base_url: str):
        self.page.goto(f"{base_url}/login")

    def login(self, username: str, password: str):
        self.USERNAME_INPUT.fill(username)
        self.PASSWORD_INPUT.fill(password)
        self.LOGIN_BUTTON.click()

