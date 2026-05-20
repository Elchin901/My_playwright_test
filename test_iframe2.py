from playwright.sync_api import Page, expect

def test_iframe2(page: Page):
    file_path = "file:///C:/Users/elchin\PycharmProjects\My_playwright_test/task2.html"
    page.goto(file_path)

    page.pause()

    reg_frame = page.frame_locator("#registration-frame")
    reg_frame.locator("#user-name").fill("elchin")
    reg_frame.locator("#course-select").select_option("python")
    reg_frame.locator("#submit-btn").click()


    expect(reg_frame.locator("#res")).to_have_text("Tamamlandı!")

    reg_frame.locator("#user-name").clear()

    expect(reg_frame.locator("#user-name")).to_be_empty()













