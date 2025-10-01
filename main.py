from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep
import os
from dotenv import load_dotenv
load_dotenv()

# get credentials from .env file
my_username = str(os.getenv("MY_USERNAME"))
my_email = str(os.environ.get("MY_EMAIL"))
my_password = str(os.getenv("MY_PASSWORD"))

# setting chrome browser
options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("https://quotes.toscrape.com/random")

# get quote text and make tweet
quote = driver.find_element(By.CSS_SELECTOR, ".text")
author = driver.find_element(By.CLASS_NAME, "author")
tags = driver.find_elements(By.CLASS_NAME, "tag")
quote = quote.text
author = author.text
tags = [f"#{tag.text}" for tag in tags]

tweet = f"{quote} - {author}\n{' '.join(tags)} ."

print(tweet)
# switch the tab
driver.get("https://x.com/i/flow/login")
sleep(15)
# login to twitter
email = driver.find_element(By.NAME, "text")
email.send_keys(my_email, Keys.ENTER)
try:
    WebDriverWait(driver,10).until(EC.presence_of_element_located((By.NAME, "text")))
    username = driver.find_element(By.NAME, "text")
    username.send_keys(my_username, Keys.ENTER)
except:
    pass

WebDriverWait(driver,30).until(EC.presence_of_element_located((By.NAME, "password")))
password = driver.find_element(By.NAME, "password")
password.send_keys(my_password, Keys.ENTER)

# post the tweet
WebDriverWait(driver,180).until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[aria-label='Post text']")))
tweet_box = driver.find_element(By.CSS_SELECTOR, "div[aria-label='Post text']")
tweet_box.send_keys(tweet)
post_button = driver.find_element(By.XPATH, '//*[@id="react-root"]/div/div/div[2]/main/div/div/div/div/div/div[3]/div/div[2]/div[1]/div/div/div/div[2]/div[2]/div[2]/div/div/div/button')
post_button.click()

sleep(5)
