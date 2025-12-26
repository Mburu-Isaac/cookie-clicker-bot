from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

def get_product_id(element):
    product_id = element.get_attribute("id")
    return int(product_id.replace("product", ""))

class CookieClicker:

    def __init__(self, link):
        self.link = link
        self.driver = webdriver.Chrome(options=chrome_options)
        self.affordable_items = []

    def get_webpage(self):
        self.driver.get(self.link)

    def select_language(self):
        language_option = self.driver.find_element(By.CSS_SELECTOR, "#promptContentChangeLanguage #langSelect-EN")
        language_option.click()

    def clicker(self):
        cookie = self.driver.find_element(By.ID, "bigCookie")
        cookie.click()

    def get_cookies_per_second_text(self):
        cookies_per_second_text = self.driver.execute_script(
            "return document.getElementById('cookiesPerSecond').textContent;"  # bypass StaleElementReferenceException
        )
        return cookies_per_second_text

    def get_affordable_item(self):
        cookies_element = self.driver.find_element(By.ID, "cookies")
        cookies_only = cookies_element.text.replace(self.get_cookies_per_second_text(), "")
        cookies = int(cookies_only.replace("cookies", "").strip().replace(",", ""))

        store_items = self.driver.find_elements(By.CSS_SELECTOR, ".product.unlocked.enabled")
        for product in store_items:
            product_price = int(product.find_element(By.CLASS_NAME, "price").text.replace(",", ""))

            if product_price <= cookies:
                self.affordable_items.append(product)

    def select_best_item(self):
        if self.affordable_items:
            best_item = max(self.affordable_items, key=get_product_id)
            best_item.click()

    def get_cookies_per_second(self):
        cookies_per_second = float(self.get_cookies_per_second_text().split(":")[1].strip())
        self.driver.quit()
        return cookies_per_second


