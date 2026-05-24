from time import sleep
from datetime import datetime
start_time = int(datetime.now().strftime("%H%M%S"))
print(start_time)
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

LINK = ("https://ozh.github.io/cookieclicker/")


chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(LINK)

sleep(3)

language = driver.find_element(By.ID,"langSelect-EN")



language.click()
sleep(3)
cookie = driver.find_element(By.ID,"bigCookie")

# while True:
#     now = int(datetime.now().strftime("%H%M%S"))
#     if now - start_time == 5:
#         print("G")
#     print("j")

import time

duration_limit = 5.0  # seconds
start_time = time.time()

class_ = "product unlocked enabled"

while True:
    # 1. Calculate current elapsed time
    elapsed = time.time() - start_time

    # 2. Check if we've reached the limit
    if elapsed >= duration_limit:
        things_i_can_buy = driver.find_elements(By.CSS_SELECTOR, ".product.unlocked.enabled")
        if things_i_can_buy:
            best_thing_i_can_buy = things_i_can_buy[-1]
            best_thing_i_can_buy.click()
        start_time = time.time()
    else:
        cookie.click()
    # This code runs repeatedly while waiting for the 5 seconds to pass