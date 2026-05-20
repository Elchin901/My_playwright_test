import json

class APIUtils:
    def __init__(self, api_request_context):
        self.api_request_context = api_request_context

    def getToken(self, login_payload):

        response = self.api_request_context.post(
            "https://rahulshettyacademy.com/api/ecom/auth/login",
            data=login_payload
        )
        assert response.ok
        return response.json()["token"]

    def createOrder(self, order_payload, token):

        response = self.api_request_context.post(
            "https://rahulshettyacademy.com/api/ecom/order/create-order",
            data=json.dumps(order_payload),
            headers={
                "Authorization": token,
                "Content-Type": "application/json"
            }
        )

        if not response.ok:
            print(f"Serverin dəqiq cavabı: {response.text()}")

        assert response.ok, f"Sifariş xətası: {response.status}"
        return response.json()["orders"][0]