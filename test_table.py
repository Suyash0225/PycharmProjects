
def test_tables(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    allhead= page.locator("th")
    for index in range(allhead.count()):
        if page.locator("th").nth(index).filter(has_text="Price").count()>0:
            colValue = index
            print(f"Price coloum Value {colValue}")
            break
    RiceRow =page.locator("tr").filter(has_text="Rice")
