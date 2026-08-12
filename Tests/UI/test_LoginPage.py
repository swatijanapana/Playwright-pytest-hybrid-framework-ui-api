from playwright.sync_api import Page, expect
from Constants import constants
from Pages.LoginPage import LoginPage
from Utilities.config_reader import get_config

config = get_config()

def test_login(page:Page):
    login_page = LoginPage(page)
    login_page.goto()
    username = config["CREDENTIALS"]["USERNAME"]
    password = config["CREDENTIALS"]["PASSWORD"]
    login_page.do_login(username,password)
    expect(page).to_have_url(constants.HOME_PAGE_URL)

def test_login_page_title(page:Page):
    login_page = LoginPage(page)
    login_page.goto()
    title = login_page.get_login_page_title()
    assert title == constants.LOGIN_PAGE_TITLE

def test_forgot_password_link_visible(page:Page):
    login_page = LoginPage(page)
    login_page.goto()
    expect(login_page.forgot_password_link).to_be_visible()

def test_username_required_exist(page:Page):
    login_page = LoginPage(page)
    login_page.goto()
    password = config["CREDENTIALS"]["PASSWORD"]
    login_page.do_login("", password)
    assert login_page.get_username_required_text()

def test_password_required_exist(page:Page):
    login_page = LoginPage(page)
    login_page.goto()
    username = config["CREDENTIALS"]["USERNAME"]
    login_page.do_login(username,"")
    assert login_page.get_password_required_text()

def test_login_blank_username_and_password(page:Page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.do_login("", "")
    username_error = login_page.get_username_required_text()
    password_error = login_page.get_password_required_text()
    assert username_error == "Required"
    assert password_error == "Required"


def test_login_invalid_credentials(page:Page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.do_login("WrongUser", "wrongpass")
    error_message = login_page.get_error_message()
    assert error_message == "Invalid credentials"