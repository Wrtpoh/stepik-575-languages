from selenium.webdriver.common.by import By


def test_product_has_add_to_basket_button(browser):
    browser.get("https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/")
    buttons = browser.find_elements(By.CSS_SELECTOR, "#add_to_basket_form button[type=submit]")
    assert len(buttons) == 1 and buttons[0].is_displayed(), "Expected one visible add button"
