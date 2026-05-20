import time
from playwright.sync_api import Page, expect


def test_shopping_flow(page: Page):

    page.goto("https://sauce-demo.myshopify.com/")
    page.locator("#product-1").click()

    page.locator("#add").click()
    time.sleep(3)

    page.goto("https://sauce-demo.myshopify.com/cart")


    page.evaluate('''() => {
        const removeBtn = document.querySelector('a[href*="quantity=0"]');
        if (removeBtn) removeBtn.click();
    }''')

    time.sleep(2)
    page.reload()

    expect(page.get_by_text("Your cart is currently empty")).to_be_visible(timeout=10000)