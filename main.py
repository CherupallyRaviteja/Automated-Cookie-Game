from  selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time,threading
chrome=webdriver.ChromeOptions()
chrome.add_experimental_option("detach",True)
driver=webdriver.Chrome(options=chrome)
driver.get("http://orteil.dashnet.org/experiments/cookie/")
count=0
def check():
    global count
    try:
        if money>factory_price:
            factory.click()
        elif money>grandma_price:
            grandma.click()
        elif money>cursor_price:
            cursor.click()
    except:
        count+=1
while True:
    count=0
    try:
        m=driver.find_element(By.ID,value="money")
        money=int(m.text)
        cursor=driver.find_element(By.XPATH,value='//*[@id="buyCursor"]/b')
        cursor_price=int((cursor.text).split("-")[1])
        grandma=driver.find_element(By.XPATH,value='//*[@id="buyGrandma"]/b')
        grandma_price=int((grandma.text).split("-")[1])
        factory=driver.find_element(By.XPATH,value='//*[@id="buyFactory"]/b')
        factory_price=int((factory.text).split("-")[1])
        button=driver.find_element(By.ID,value="cookie")
        button.click()
        threading.Timer(45.0,check).start()
    except:
        count+=1



