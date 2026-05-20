import pytest
import json


def get_data():
    with open("data/user_data.json") as f:
        return json.load(f)



def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chromium", help="test ucun browser sec"
    )


@pytest.fixture()
def setup(request, playwright):
    browser_selection = request.config.getoption("browser_name")

    if browser_selection == "chrome" or browser_selection == "chromium":
        browser = playwright.chromium.launch(headless=False)
    elif browser_selection == "firefox":
        browser = playwright.firefox.launch(headless=False)
    elif browser_selection == "webkit":
        browser = playwright.webkit.launch(headless=False)
    else:
        browser = playwright.chromium.launch(headless=False)


    context = browser.new_context()


    context.tracing.start(screenshots=True, snapshots=True, sources=True)


    page = context.new_page()

    print(f"\nSecilen browser: {browser_selection}")

    yield page


    context.tracing.stop(path="test-results/trace.zip")

    page.close()
    context.close()
    browser.close()



@pytest.fixture(params=get_data(), ids=[d["user_email"] for d in get_data()])
def load_user_data(request):
    return request.param









