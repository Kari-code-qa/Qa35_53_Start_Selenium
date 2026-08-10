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



# поиск элемента логин фонбук xpath

    email= driver.find_element(By.XPATH, "//input[@name='email']")
    print(email.get_attribute("name"))
    password= driver.find_element(By.XPATH, "//input[@name='password']")
    print(password.get_attribute("name"))
    button_login= driver.find_element(By.XPATH, "//button[@name='login']")
    print(button_login.get_attribute("type"))
    button_registration= driver.find_element(By.XPATH, "//button[@name='login']")
    print(button_registration.get_attribute("type"))













    input("press enter to exit")

finally:
    driver.quit()







