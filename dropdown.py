from playwright.sync_api import Page, expect


def test_dropdown(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
#    page.get_by_label("Country:").select_option("India")
    dropdown= page.locator("#country>option")
    print(dropdown.count())
    for drop in dropdown:
        print(drop.text)
