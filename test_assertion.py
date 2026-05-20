from playwright.sync_api import Page, expect


def test_visibility_and_assertions(page: Page):

    page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")


    start_button = page.locator("#start button")
    finish_text = page.locator("#finish h4")
    loading_bar = page.locator("#loading")


    expect(finish_text).to_be_hidden()
    start_button.click()
    expect(loading_bar).to_be_visible()
    expect(finish_text).to_be_visible(timeout=10000)


    expect(finish_text).to_have_text("Hello World!")

    print("Test uğurla tamamlandı: Hello World göründü!")