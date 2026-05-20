class CartPage:
    def __init__(self, page):
        self.page = page

        self.cart_products = page.locator(".cartSection h3")
        self.checkout_button = page.locator("text=Checkout")

    def verify_product_is_displayed(self, product_name):

        self.cart_products.first.wait_for(state="visible", timeout=10000)


        all_products_in_cart = self.cart_products.all_text_contents()


        for item in all_products_in_cart:
            if item.strip().upper() == product_name.strip().upper():
                return True


        return False

    def go_to_checkout(self):
        self.checkout_button.click()
