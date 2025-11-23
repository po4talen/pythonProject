from playwright.sync_api import sync_playwright
from page_objects.application import App
import pytest
import requests

API_KEY = "reqres-free-v1"
BASE_URL = "https://the-internet.herokuapp.com"

@pytest.fixture
def get_playwright():
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture
def desktop_app(get_playwright):
    app = App(get_playwright, base_url=BASE_URL)
    app.goto('/')
    yield app
    app.close()


@pytest.fixture()
def api_client():
    session = requests.Session()
    session.headers.update({
        "x-api-key": API_KEY,
        "Accept": "application/json",
        "Content-Type": "application/json",
    })
    yield session
    session.close()



