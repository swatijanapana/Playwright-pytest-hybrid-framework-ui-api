from playwright.sync_api import Page

"""This class is the parent of all pages and contain all the generic methods and utilities for all the pages"""

class BasePage:

    def __init__(self, page: Page):
        self.page = page





