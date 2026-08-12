import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(params=["chromium", "firefox", "msedge"])
def page(request):
    with sync_playwright() as p:
        if request.param == "chromium":
            browser = p.chromium.launch(headless=True)
        elif request.param == "firefox":
            browser = p.firefox.launch(headless=True)
        else:
            browser = p.chromium.launch(channel= "msedge",headless=True)
        page = browser.new_page()
        yield page
        browser.close()
