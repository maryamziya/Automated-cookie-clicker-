from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

LINK = "https://appbrewery.github.io/fake-newsletter-signup/"


chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(LINK)

f_name = driver.find_element(By.NAME,value="fName")
l_name = driver.find_element(By.NAME,value="lName")
email = driver.find_element(By.NAME,value="email")

f_name.send_keys("Sorry",Keys.ENTER)
l_name.send_keys("Sir",Keys.ENTER)
email.send_keys("SorrySir@gmail.com",Keys.ENTER)