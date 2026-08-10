from selenium import webdriver
from selenium.webdriver.common.by import By

page_url = "file:///C:/Users/Karina/Downloads/21.index%203%20(1).html"
pass

from pathlib import Path

html_file =Path(__file__).parent/"21.index 3 (1).html"
page_url = html_file.as_uri()

driver= webdriver.Chrome()

try:
    driver.get(page_url)

    input("press enter to exit")

    button= driver.find_element(By. TAG_NAME,"button")
    button_1 = driver.find_element(By.CSS_SELECTOR, "button")

    print(button.tag_name)
    print(button.text)

    print(button_1.tag_name)
    print(button_1.text)

    links= driver.find_elements(By.TAG_NAME,"a")
    links_1= driver.find_elements(By.CSS_SELECTOR,"a")
    print(len(links))
    for link in links:
        print(link.text)

    print(len(links_1))
    for link in links_1:
        print(link.text)


    container=driver.find_element(By.CSS_SELECTOR,".container")

    nav = driver.find_element(By.ID,"nav")
    nav_1= driver.find_element(By.CSS_SELECTOR,"#nav")

    print("nav id:" , nav.tag_name)
    print("nav_1 id:" , nav_1.tag_name)


    href =driver.find_element(By.CSS_SELECTOR,"[href='#item1']")




finally:
    driver.quit()


    








