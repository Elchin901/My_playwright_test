from pageObjects.CartPage import CartPage


class DashboardPage:
    def __init__(self, page):
        self.page = page
        self.products = page.locator(".card-body")
        self.cart_button = page.locator("[routerlink*='cart']")
        self.spinner = page.locator(".ngx-spinner-overlay")

    def add_product_to_cart(self, product_name):

        self.cart_button.wait_for(state="visible")
        self.products.first.wait_for(state="visible")

        count = self.products.count()
        for i in range(count):
            if self.products.nth(i).locator("b").text_content() == product_name:

                self.products.nth(i).locator("text= Add To Cart").click()
                break

        self.spinner.wait_for(state="hidden")


    def navigate_to_cart(self):
        self.cart_button.click()

        return CartPage(self.page)