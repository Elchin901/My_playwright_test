from playwright.sync_api import Page, expect

def test_alerts(page: Page):

    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    page.pause()
    page.on("dialog", lambda dialog: print(f"Alert mesajı: {dialog.message}") or dialog.accept())

    button = page.get_by_role("button", name="Click for JS Alert")
    button.click()
    result = page.locator("#result")
    expect(result).to_have_text("You successfully clicked an alert")

    print("all good")