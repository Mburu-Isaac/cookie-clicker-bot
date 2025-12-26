from game import CookieClicker
import time

cookie_clicker = CookieClicker("http://ozh.github.io/cookieclicker/")
cookie_clicker.get_webpage()
time.sleep(10)
cookie_clicker.select_language()

start = time.time()
timeout = start + (60 * 5)

while True:

    cookie_clicker.clicker()

    if time.time() - start >= 5:
        cookie_clicker.get_affordable_item()
        cookie_clicker.select_best_item()

        if time.time() < timeout:
            start = time.time()
            continue
        else:
            cookies_per_second = cookie_clicker.get_cookies_per_second()
            print(f"cookies/second: {cookies_per_second}")
            break


















