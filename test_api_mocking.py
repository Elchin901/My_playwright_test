import json
from playwright.sync_api import Playwright, sync_playwright, expect

def test_orders_mocking(page):
    page.route("**/api/ecom/order/get-orders-for-customer/*", lambda route: route.fulfill(
        status=200,
        content_type="application/json",
        body=json.dumps({"data": [], "message": "No Orders Found"})  # Boş siyahı göndəririk
    ))

    page.goto("https://rahulshettyacademy.com/client/dashboard/myorders")

    expect