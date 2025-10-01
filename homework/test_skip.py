"""
Параметризуйте фикстуру несколькими вариантами размеров окна
Пропустите мобильный тест, если соотношение сторон десктопное (и наоборот)
"""
import pytest
from selene import browser, be

@pytest.mark.parametrize("width,height", [
    pytest.param(1920, 1080, marks=pytest.mark.desktop),
    pytest.param(1440, 900, marks=pytest.mark.desktop),
    pytest.param(800, 600,  marks=pytest.mark.mobile),
    pytest.param(800, 480,  marks=pytest.mark.mobile),
])
def test_sign_in(width, height, request):
    if request.node.get_closest_marker("desktop"):
        expected = "desktop"
    else:
        expected = "mobile"

    # Выбор: например, запускаем только desktop
    if expected != "desktop":
        pytest.skip("Пропуск, потому что не desktop")

    browser.config.window_width = width
    browser.config.window_height = height
    browser.open("https://github.com")
    browser.element('.HeaderMenu-link--sign-in').should(be.visible).click()