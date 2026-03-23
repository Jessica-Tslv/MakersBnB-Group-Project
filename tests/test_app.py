from playwright.sync_api import Page, expect
from lib.user_repository import UserRepository
from lib.users import User

# Tests for your routes go here

"""
We can render the home page
"""
def test_get_homepage(page:Page, test_web_address):
    # We load a virtual browser and navigate to the /index page
    page.goto(f"http://localhost:5001/")

    # We assert that it has the text "Create an account"
    expect(page).to_have_title("MakersBnB | Sign Up")

"""
Testing the flow for sign up with email that already exists!!!
"""

def test_signup_flow(page: Page, test_web_address):
    page.goto("http://localhost:5001/")
    page.fill('input[name="name"]', "Test")
    page.fill('input[name="email"]', "test2@emaaail.com")
    page.fill('input[name="password"]', "password1234")

    page.click("text=Sign up")
    expect(page).to_have_url("http://localhost:5001/")

"""
Testing the login flow
"""

def test_login_flow(page: Page, test_web_address):
    page.goto("http://localhost:5001/login")
    page.fill('input[name="email"]', "test1@emaaail.com")
    page.fill('input[name="password"]', "password1234")
    page.click("text=Login!")
    expect(page).to_have_url("http://localhost:5001/userpage?msg=test1@emaaail.com")

"""
Testing /spaces page
"""
def test_view_spaces(page: Page):
    page.goto("http://localhost:5001/spaces")

    expect(page.locator("h1")).to_contain_text("Available Spaces")