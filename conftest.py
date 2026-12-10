import pytest
from seleniumbase import sb_cdp
from playwright.sync_api import sync_playwright
from utils.credentials import get_pairs
from dotenv import load_dotenv

load_dotenv()

def pytest_generate_tests(metafunc):
    if {'key_path', 'password_path'}.issubset(metafunc.fixturenames):
        pairs = get_pairs()
        metafunc.parametrize('key_path, password_path', pairs)

@pytest.fixture
def sb():
    sb = sb_cdp.Chrome()
    yield sb
    sb.quit()

@pytest.fixture
def browser(sb):
    endpoint_url = sb.get_endpoint_url()
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(endpoint_url, slow_mo=1000)
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    context = browser.contexts[0]
    page = context.new_page()
    yield page
    page.close()