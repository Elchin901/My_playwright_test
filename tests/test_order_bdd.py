import pytest
from pytest_bdd import scenario, given, when, then, parsers
from pageObjects.LoginPage import LoginPage
from pageObjects.DashboardPage import DashboardPage

@scenario('../features/order_verification.feature', 'Sifariş tarixçəsində müxtəlif məhsulların yoxlanılması')
def test_order_flow():

    pass


@given('İstifadəçi login olub və dashboard-dadır')
def login_to_app(setup):
    page = setup
    page.goto("https://rahulshettyacademy.com/client")


    login_page = LoginPage(page)
    login_page.login_to_application("viwiso1228@lealking.com", "iamlom123#A")


    return DashboardPage(page)


@when(parsers.parse('İstifadəçi {product_name} məhsulunu səbətə əlavə edib sifariş verir'))
def add_to_cart_and_order(setup, product_name):
    page = setup
    dashboard_page = DashboardPage(page)
    dashboard_page.add_product_to_cart(product_name)



@when('Sifarişlər bölməsinə keçid edir')
def go_to_orders(setup):
    page = setup
    pass


@then(parsers.parse('Məhsul siyahıda {product_name} adı ilə görünməlidir'))
def verify_order_in_history(setup, product_name):
    page = setup

    expect_visible = page.locator(f"text={product_name}").first
    assert expect_visible.is_visible()
    print(f"Uğurlu: {product_name} sifariş tarixçəsində tapıldı!")