from playwright.sync_api import Page, expect

def test_iframe(page:Page):

    file_path = "file:///C:/Users/elchin/PycharmProjects/My_playwright_test/test_iframe.html"
    page.goto(file_path)

    #page.pause()
    my_frame = page.frame_locator("#test-iframe")


    my_frame.locator("#frame-input").fill("Hello World")

    expect(my_frame.locator("#frame-input")).to_have_value("Hello World")