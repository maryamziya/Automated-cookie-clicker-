from selenium import webdriver
from selenium.webdriver.common.by import By

URL = "https://www.python.org/"

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(URL)
# price_dollar = driver.find_element(By.CLASS_NAME, value="a-price-whole").text
# price_cents = driver.find_element(By.CLASS_NAME, value="a-price-fraction").text
# print(f"{price_dollar}.{price_cents}")
output = {}
events = driver.find_elements(By.XPATH,value='/html/body/div/div[3]/div/section/div[3]/div[2]/div/ul/li/a')
times = driver.find_elements(By.XPATH,value='/html/body/div/div[3]/div/section/div[3]/div[2]/div/ul/li/time')
times_list =[time.text for time in times]
names_list =[name.text for name in events]
print(times_list)
for i in range(len(times_list)):
    value={}
    value["time"] = times_list[i]
    value["name"] = names_list[i]
    output[i] = value


print(output)






driver.quit()




























