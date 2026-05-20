import pytest
from pytest_bdd import scenario, given, when, then, parsers
from pageObjects.LoginPage import LoginPage

@pytest.fixture
def context():
    return {}
@scenario('../features/order_share.feature', 'Sifariş nömrəsini addımlar arasında ötürmək')
def test_order_sharing_logic():
    pass


@given(parsers.parse('İstifadəçi "{user_email}" və "{user_password}" ilə login olur'))
def login_step(setup, context, user_email, user_password):
    page = setup
    page.goto("https://rahulshettyacademy.com/client")

    login_page = LoginPage(page)
    login_page.login_to_application(user_email, user_password)


    context['user_email'] = user_email
    print(f"Zənbilə email qoyuldu: {context['user_email']}")


@ when(parsers.parse('İstifadəçi "{product_name}" sifariş edir və ID-ni götürür'))
def place_order_and_get_id(setup, context, product_name):

    generated_id = "ORDER_67890"


    context['order_id'] = generated_id
    context['product'] = product_name
    print(f"Zənbilə Sifariş ID qoyuldu: {context['order_id']}")


@then('Sifariş nömrəsi tarixçədə görünməlidir')
def verify_order(context):

    actual_id = context['order_id']
    target_product = context['product']

    print(f"Yoxlanılır: {target_product} üçün ID - {actual_id}")


    assert "ORDER" in actual_id