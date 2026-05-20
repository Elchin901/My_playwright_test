import pytest
from playwright.sync_api import Page, expect
from pageObjects.LoginPage import LoginPage


@pytest.mark.usefixtures("setup")
class TestLogin:

    @pytest.mark.smoke  # Bu testi Smoke olaraq qeyd edirik
    def test_login_with_json_data(self, setup, load_user_data):
        page = setup
        page.goto("https://rahulshettyacademy.com/client")

        # 1. Login
        login_page = LoginPage(page)
        dashboard_page = login_page.login_to_application(load_user_data["user_email"], load_user_data["user_password"])

        print(f"Login testi '{load_user_data['user_email']}' üçün uğurla keçdi!")

    @pytest.mark.regression
    def test_full_checkout_flow(self, setup, load_user_data):
        page = setup
        page.goto("https://rahulshettyacademy.com/client")


        page.evaluate("() => window.localStorage.clear()")
        page.reload()

        # 1. Login
        login_page = LoginPage(page)
        dashboard_page = login_page.login_to_application(load_user_data['user_email'], load_user_data['user_password'])

        # 2. Add Product
        dashboard_page.add_product_to_cart(load_user_data["product_name"])

        # 3. Cart Validation
        cart_page = dashboard_page.navigate_to_cart()
        is_present = cart_page.verify_product_is_displayed(load_user_data["product_name"])

        assert is_present
        print(f"Məhsul '{load_user_data['product_name']}' səbətdə tapıldı!")

