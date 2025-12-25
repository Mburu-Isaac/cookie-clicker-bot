from selenium import webdriver
from selenium.webdriver.common.by import By
import time

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("http://ozh.github.io/cookieclicker/ ")

time.sleep(10)

language_option = driver.find_element(By.CSS_SELECTOR, "#promptContentChangeLanguage #langSelect-EN")
language_option.click()

cookie = driver.find_element(By.ID, "bigCookie")

start = time.time()
timeout = start + (60 * 5)

while True:

    cookie.click()

    if time.time() - start >= 5:

        cookies_element = driver.find_element(By.ID, "cookies")
        cookies_per_second_text = driver.execute_script(
            "return document.getElementById('cookiesPerSecond').textContent;"  # bypass StaleElementReferenceException
        )
        cookies_per_second = float(cookies_per_second_text.split(":")[1].strip())
        # print(cookies_per_second)
        cookies_only = cookies_element.text.replace(cookies_per_second_text, "")
        cookies = int(cookies_only.replace("cookies", "").strip())
        # print(cookies)

        affordable_items = []

        store_items = driver.find_elements(By.CSS_SELECTOR, ".product.unlocked.enabled")
        for product in store_items:
            product_price = int(product.find_element(By.CLASS_NAME, "price").text.replace(",", ""))
            # print(product_price)

            if product_price <= cookies:
                affordable_items.append(product)


        def get_product_id(element):

            element_id = element.get_attribute("id")
            return int(element_id.replace("product", ""))


        if affordable_items:
            best_item = max(affordable_items, key=get_product_id)
            best_item.click()

        if time.time() < timeout:
            start = time.time()
            continue
        else:
            print(f"cookies/second: {cookies_per_second}")
            break


driver.quit()
















