from pathlib import Path
from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page, sb):
        self.page = page
        self.sb = sb
        self.key_button = page.get_by_role('button', name='Особистий ключ')
        self.key_input = page.locator('input[type=file]')
        self.password_input = page.locator('input[type=password]')
        self.continue_button = page.get_by_role('button', name='Продовжити')
        self.understand_button = page.get_by_role('button', name='Зрозуміло')

    def click_key(self):
        self.key_button.click()

    def enter_key(self, key_path: Path):
        self.key_input.set_input_files(str(key_path))

    def enter_password(self, password_path: Path):
        with open(password_path, encoding='utf-8') as p:
            password = p.read()
        self.password_input.fill(password)

    def click_continue(self):
        self.continue_button.click()

    def sleep(self):
        self.sb.sleep(2)

    def solve_captcha(self):
        self.sb.solve_captcha()

    def wait_for_element(self):
        self.sb.wait_for_element_absent('input[disabled]')

    def show_error(self):
        expect(self.understand_button).to_be_hidden()
    

