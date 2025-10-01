import time

import pytest
from selene import be, browser

@pytest.fixture
def setup_size(request):
    width, height = request.param
    browser.config.window_width = width
    browser.config.window_height = height
    return width, height


@pytest.mark.parametrize("setup_size", [
    (1920, 1080),
    (1600, 900)
], indirect=True)
def test_sign_in_desktop(setup_size, request):
    browser.open("https://github.com")
    browser.element(".HeaderMenu-link--sign-in").should(be.visible).click()


@pytest.mark.parametrize("setup_size", [
    (800, 480),
    (600, 400)
], indirect=True)
def test_sign_in_mobile(setup_size):
    browser.open("https://github.com")
    time.sleep(15)
    browser.element('.HeaderMenu-toggle-bar').should(be.visible).click()
    browser.element('.HeaderMenu-button').should(be.visible).click()
