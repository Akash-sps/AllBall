from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By


class Login:

    button_webapp_xpath = '//span[text()="Discover the All Ball web app"]'
    button_leagueAdmin_class = "login-btn"
    textfield_email_id = "input-loginemail"
    textfield_password_id = "input-loginPassword"
    button_submit_xpath = '//button[@type="submit"]'

    def __init__(self,driver):
        self.driver = driver

    def titlepage(self):
        #get title page
        pass

    def btnwebapp(self):
        asd = self.driver.find_element(By.XPATH,self.button_webapp_xpath)
        asd.click()

    def btnleagueAdmin(self):
        self.driver.find_element(By.CLASS_NAME,self.button_leagueAdmin_class).click()

    def setemail(self,email):
        self.driver.find_element(By.ID, self.textfield_email_id).clear()
        self.driver.find_element(By.ID,self.textfield_email_id).send_keys(email)

    def setpassword(self,password):
        self.driver.find_element(By.ID, self.textfield_password_id).clear()
        self.driver.find_element(By.ID,self.textfield_password_id).send_keys(password)

    def btnsubmit(self):
        self.driver.find_element(By.XPATH,self.button_submit_xpath).click()
        sleep(10)
