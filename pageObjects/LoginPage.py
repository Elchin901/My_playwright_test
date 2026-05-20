from pageObjects.DashboardPage import DashboardPage

class LoginPage:
    def __init__(self, page):
        self.page = page
        self.user_email_input = page.locator("#userEmail")
        self.user_password_input = page.locator("#userPassword")
        self.login_button = page.locator("[value='Login']")

    def navigate(self):
        self.page.goto("https://rahulshettyacademy.com/client")

    def login_to_application(self, email, password):
        self.user_email_input.fill(email)
        self.user_password_input.fill(password)
        self.login_button.click()

        self.page.wait_for_load_state("networkidle")

        return DashboardPage(self.page)