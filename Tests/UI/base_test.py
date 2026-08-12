from playwright.sync_api import Page, expect

from Constants.constants import HOME_PAGE_URL
from Pages.LoginPage import LoginPage
from Utilities.config_reader import get_config


config = get_config()

def  login_and_get_home(page:Page):

    login_page = LoginPage(page)
    login_page.goto()
    login_page.do_login(
        config["CREDENTIALS"]["USERNAME"],
        config["CREDENTIALS"]["PASSWORD"]
    )
    return login_page