from selenium.webdriver import ActionChains
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from time import sleep

browser = None

class utilities:

    def __init__(self,driver):
        self.driver = driver

    def exp_waitvisible(self,el_path):
        wait = WebDriverWait(self.driver, 15)
        eleme = wait.until(expected_conditions.visibility_of_element_located(el_path))
        return eleme

    def exp_waitclickable(self,el_path):
        wait = WebDriverWait(self.driver, 15)
        eleme = wait.until(expected_conditions.element_to_be_clickable(el_path))
        eleme.click()

    def imp_wait(self):
        self.driver.implicitly_wait(8)

    def actionclick(self,ele_path):
        action = ActionChains(self.driver)
        action.move_to_element(ele_path).click().perform()

    def hover_at_pixel_offset(self, element, x_offset, y_offset):
        actions = ActionChains(self.driver)
        actions.move_to_element_with_offset(element, x_offset, y_offset).perform()
        sleep(2)
        actions.move_to_element_with_offset(element, x_offset, y_offset).click().perform()