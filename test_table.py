from playwright.sync_api import Page, expect
def test_table(page: Page):
    file_path = "file:///C:/Users/elchin\PycharmProjects\My_playwright_test/task_table.html"
    page.goto(file_path)

    page.pause()



    rows = page.locator("#employee-table tr").all()
    for row in rows:
        if row.locator("button").count() > 0:
            row.locator("button").click()

            expect(row.locator("button")).to_have_text("Aktiv")









