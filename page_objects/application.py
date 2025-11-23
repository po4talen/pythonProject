from playwright.sync_api import Playwright

class App:
    def __init__(self,playwright: Playwright, base_url: str, headless= False):
        self.browser = playwright.chromium.launch(headless=headless)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        self.base_url = base_url

    def goto(self,endpoint:str):
        self.page.goto(self.base_url + endpoint)

    def close(self):
        self.page.close()
        self.context.close()
        self.browser.close()