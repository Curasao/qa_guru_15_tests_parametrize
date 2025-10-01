import pytest
from selene import browser

@pytest.fixture(params=[
    (1920, 1080, "desktop"),
    (1440, 900, "desktop"),
    (1366, 768, "desktop"),
    (1280, 768, "desktop"),
    (800, 600, "mobile"),
    (800, 480, "mobile"),
])
def setup_browser(request):
    width, height, device_type = request.param

    browser.config.base_url = "https://github.com"
    browser.driver.set_window_size(width, height)
    browser.config.device_type = device_type

    yield browser
    browser.quit()