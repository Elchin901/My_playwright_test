from itertools import product

from playwright.sync_api import Playwright, expect
from APIUtils2 import  APIUtils2

def test_e2e_web_api(playwright: Playwright):
    user_creds ={
        "userEmail": "rahulshetty@gmail.com",
        "userPassword": "Iamking@000"
    }

    product_id = "6960eae1c941646b7a8b3ed3"

    api_context = playwright.request.new_context()

    api_utils = APIUtils2(api_context)
    token = api_utils.getToken(user_creds)
    print(f"Menim giris acarim(Token): {token}")

    order_payload = {
        "orders":[
            {
                "country": "Azerbaijan",
                "productOrderedId": product_id,
            }
        ]
    }

    order_id = api_utils.createOrder(order_payload, token)
    print(f"Yaradilan sifaris nomresi): {order_id}")


    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://rahulshettyacademy.com/client")
    page.add_init_script(f"localStorage.setItem('token', '{token}')")
    page.goto("https://rahulshettyacademy.com/client/dashboard/myorders")

    page.wait_for_selector("tbody tr")


    order_row = page.locator("tbody tr").filter(has_text=order_id)
    order_row.get_by_role("button", name="View").first.click()


    final_id_locator = page.locator(".col-text")
    expect(final_id_locator).to_be_visible()
    expect(final_id_locator).to_contain_text(order_id)

    print(f"UĞURLU! Sifariş {order_id} həm API-da yaradıldı, həm də UI-da təsdiqləndi.")



