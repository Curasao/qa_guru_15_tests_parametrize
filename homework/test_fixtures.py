"""
Сделайте разные фикстуры для каждого теста, которые выставят размеры окна браузера
"""
import pytest

from selene import be, browser



@pytest.mark.parametrize("width,height", [
    (1920, 1080),
    (1200, 800)
], ids=['desktop'])
def test_sign_in_with_parametrize(width, height):
    browser.config.window_width = width
    browser.config.window_height = height
    browser.open('https://github.com')
    browser.element('.HeaderMenu-link--sign-in').should(be.visible).click()

@pytest.mark.parametrize("width,height", [
    (2400, 1080),
    (3120, 2140)
], ids=['mobile_3120', 'mobile_2140'])
def test_sign_in_with_parametrize(width, height):
    browser.config.window_width = width
    browser.config.window_height = height
    browser.open('https://github.com')
    browser.element('.HeaderMenu-link--sign-in').should(be.visible).click()




