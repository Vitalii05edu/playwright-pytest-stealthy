from playwright.sync_api import Page, expect

class ProflePage:
    def __init__(self, page: Page):
        self.page = page
        self.open_button = page.get_by_role('button', name='Відкрити меню профілю')

    def is_button_visible(self):
        expect(self.open_button).to_be_visible(timeout=8000)
