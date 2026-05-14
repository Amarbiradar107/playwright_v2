import time

from playwright.sync_api import Page

# def test_basic_tests(playwright):
#     browser = playwright.chromium.launch(headless=False)
#     context = browser.new_context()
#     page = context.new_page()
#     page.goto("https://rahulshettyacademy.com/AutomationPractice/")
#
#
# def test_browser_launch(page:Page):
#     page.goto("https://rahulshettyacademy.com/AutomationPractice/")


def test_base_locators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("username").fill("rahulshettyacademy")
    page.get_by_label("password").fill("Learning@830$3mK2")
    page.locator("//input[@value='admin']").click()
    page.wait_for_selector("//input[@type='checkbox']").check()
    page.wait_for_selector("//input[@id='signInBtn']").click()

    page.locator("//a[@class='nav-link btn btn-primary']").text_content()
    actual_title = page.title()
    expectd_title="ProtoCommerce"

    assert actual_title == expectd_title
    print("sucessfully logged in")


def test_add_item(page:Page):
    page.goto("https://rahulshettyacademy.com/angularpractice/shop")

    # currentTime = time.time()
    items_card = page.locator("//app-card-list[@class='row']/app-card[@class='col-lg-3 col-md-6 mb-3']")
    for i in range(items_card.count()):
        # print(f"item no : {i}")
        item_name = items_card.nth(i).locator("h4 a").text_content()
        if item_name == "Samsung Note 8":
            items_card.nth(i).locator("button").click()
            break
        break

    # execution_time = time.time() - currentTime
    # print("execution time:", execution_time)
    #
    # currentTime2 = time.time()
    # productsection = page.locator("app-card").filter(has_text="Samsung Note 8")
    # productsection.get_by_role("button").click()
    # execution_time2 = time.time() - currentTime2
    # print("execution time 2:", execution_time2)



