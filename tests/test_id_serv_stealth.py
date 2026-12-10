import os
from pathlib import Path
from playwright.sync_api import Page
from pages.id_serv_login_page import LoginPage
from pages.id_serv_profile_page import ProflePage

url = os.getenv('BASE_URL')

def test_digital_signature(page: Page, sb, key_path: Path, password_path: Path):
    login_page = LoginPage(page, sb)
    profile_page = ProflePage(page)

    page.goto(url)
    login_page.click_key()
    login_page.enter_key(key_path)
    login_page.enter_password(password_path)
    login_page.click_continue()

    login_page.show_error()

    login_page.sleep()
    login_page.solve_captcha()
    login_page.wait_for_element()
    login_page.sleep()

    profile_page.is_button_visible()
