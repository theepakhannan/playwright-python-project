from playwright.sync_api import Page


def test_valid_login(page: Page):

    page.goto("https://practicetestautomation.com/practice-test-login/")

    page.fill("#username", "student")
    page.fill("#password", "Password123")

    page.click("#submit")

    assert "Logged In Successfully" in page.text_content("body")


def test_invalid_login(page: Page):

    page.goto("https://practicetestautomation.com/practice-test-login/")

    page.fill("#username", "wrong")

    page.fill("#password", "wrongpass")

    page.click("#submit")

    assert "Your username is invalid!" in page.text_content("#error")