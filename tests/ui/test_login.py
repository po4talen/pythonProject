from playwright.sync_api import expect
from page_objects.page_login import Login

def test_login_success(desktop_app):
    login_page = Login(desktop_app.page)
    login_page.open(desktop_app.base_url)
    login_page.login("tomsmith", "SuperSecretPassword!")
    expect(login_page.SUCCESS_MSG).to_be_visible()
    expect(login_page.SUCCESS_MSG).to_contain_text("You logged into a secure area!")

def test_login_failed_wrong_login(desktop_app):
    login_page = Login(desktop_app.page)
    login_page.open(desktop_app.base_url)
    login_page.login("wrongname", "SuperSecretPassword!")
    expect(login_page.SUCCESS_MSG).to_be_visible()
    expect(login_page.SUCCESS_MSG).to_contain_text("Your username is invalid!")

def test_login_failed_wrong_password(desktop_app):
    login_page = Login(desktop_app.page)
    login_page.open(desktop_app.base_url)
    login_page.login("tomsmith", "WrongPassword!")
    expect(login_page.SUCCESS_MSG).to_be_visible()
    expect(login_page.SUCCESS_MSG).to_contain_text("Your password is invalid!")

