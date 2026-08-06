from selenium import webdriver
from selenium.webdriver.common.by import By
driver= webdriver.Chrome()
try:
    driver.get("https://telranedu.web.app/login")

    head = driver.find_element(By.CSS_SELECTOR,"head")
    print(head.tag_name)

    title = driver.find_element(By.CSS_SELECTOR, "title")
    print(title.tag_name)

    div = driver.find_element(By.ID, "root")
    print(div.tag_name)

    cont=driver.find_element(By.CSS_SELECTOR,".container")
    print(cont.text)

    input("press enter to exit")

finally:
    driver.quit()





