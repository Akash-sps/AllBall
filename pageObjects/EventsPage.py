from enum import unique
from logging import exception

from utilities import utils
from utilities.utils import utilities
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

class Events:

    tablelist_eventsname_xpath = '//tbody[@role="rowgroup"]//tr//following-sibling::td//span'
    listelement_eventfuctions_class = "content d-flex flex-column-fluid events-sidebar-wrapper"
    listelementsingle_eventfunctions_xpath = '//a[text()="Event Schedule"]'
    button_eventscheduler_xpath = '//button[@value="event-scheduler"]'
    button_gamegridscroller_class = "container-wrapper-grid false"
    button_venueselect_id = "dropdown-basic"
    listelements_venue_xpath = '//div[@class="venueNameBlock"]//div//p[@class="mb-0"]//span'
    listelements_courtone_xpath = '//div[@class="courtNameBlock"]' #This is the court names list and need to combine with list 2
    listelements_courttwo_xpath = '//div[@class="courtNameBlock"]//span' #This is another court names list, need to combine with 1
    hoverbutton_gamecell_xpath = '//div[contains(@id,"time-block-540") and contains(@data-court,"65268166419984314752b232")]' #hover action can be applied
    table_grid_xpath = '//div[@class="container-wrapper-grid false"]'
    dropdownselect_divisionselectorhome_xpath = '//div[contains(@class,"div-home")]//select[@id="dropdown-division"]' #This is a select dropdown use select class to access
    listelements_homedivision_xpath = '//div[contains(@class,"div-home")]//select//option' #This will contain the list of divisions in home dropdown
    checkbox_divisionselectoraway_xpath = '//input[@id="flexCheckDefault"]' #This keeps the check that the away team is from same division / uncheck it to select teams from different division
    dropdownselect_divisionselectoraway_id = '//select[@id="dropdown-divisionB"]' #This option comes when "checkbox_divisionselectoraway_id" is unchecked
    listelements_awaydivision_xpath = '//select[@id="dropdown-divisionB"]//option'
    dropdownselect_teamselectorhome_xpath = '//select[@name="teamA"]'
    listelements_hometeam_xpath = '//select[@id="dropdown-teamA"]//option'
    dropdownselect_teamselectoraway_xpath = '//select[@name="teamB"]'
    listelements_awayteam_xpath = '//select[@id="dropdown-teamB"]//option'
    button_Add_xpath = '//button[text()="Add"]'

    #GRID SCROLLER XPATHS
    cell_celltime_xpath = '//div[@class="schedule-slot-base schedule-slot-empty"]//div[contains(@id,"time-block-360")]'
    table_gridscroller_xpath = '//div[@class="sticky-grid__container"]'
    list_courtnames_xpath = '//span[@style="font-size: 12px; line-height: 16px; font-weight: 500; color: rgb(23, 25, 27);"]'
    list_venuenamescontainer_css = '.venue-name-container'
    list_courtid_xpath = '//div[@class="sticky-grid__data__column d-flex justify-content-center align-items-center false"]'
    cell_hover_xpath = '//div[@data-time="07:00 AM" and @class="time-block "]//parent::div[contains(@data-dateformatted,"2025-01-22")]//parent::div[@data-targetcourtid="655b4aed66a0c4c0f94d6ea9" and @class="sticky-grid__data__column d-flex justify-content-center align-items-center false"]'

    #GAME CREATION XPATHS
    cell_cellgame_xpath = '//div[@id="time-block-540-655c65ac38223f3625aedcd1"]'
    cell_hoverclick_xpath = ''


#Constructor
    def __init__(self,driver):
        self.homedivision = None
        self.hometeam = None
        self.awayteam = None
        self.new_list = []
        self.element_id_list = []
        self.driver = driver
        utilities.imp_wait(self)
#
#Finds and clicks on the event name
    def eventlist(self,event_name):
        eventlists = self.driver.find_elements(By.XPATH, self.tablelist_eventsname_xpath)
        getbrowser = utils.browser
        for i in eventlists:
            if event_name == i.text:
                eventfinalcursor = self.driver.find_element(By.XPATH,'//span[text()="Akash QA Event"]//parent::td[@role="cell"]')
                if getbrowser == 'chrome':
                    action = ActionChains(self.driver)
                    action.move_to_element(eventfinalcursor).perform()
                elif getbrowser == 'firefox':
                    self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", eventfinalcursor)
                utilities.exp_waitclickable(self, i)
                break

#Clicks on Event Schedule list element
    def singleeventoption(self):
        try:
            eleme = self.driver.find_element(By.XPATH,self.listelementsingle_eventfunctions_xpath)
            utilities.exp_waitclickable(self, eleme)
        except:
            sleep(5)
            self.driver.find_element(By.XPATH, self.listelementsingle_eventfunctions_xpath).click()

#Clicks on Event Scheduler button
    def btneventscheduler(self):
        try:
            eleme = self.driver.find_element(By.XPATH, self.button_eventscheduler_xpath)
            utilities.exp_waitclickable(self, eleme)
        except:
            sleep(5)
            self.driver.find_element(By.XPATH, self.button_eventscheduler_xpath).click()

#"""Scrolls through the table"""
    def tablescroll(self):
        sleep(6)
        venuenames = self.driver.find_elements(By.CSS_SELECTOR,self.list_venuenamescontainer_css)
        length_venue = len(venuenames)
        # print(f"Total elements: {length_venue}")
        for i in range(length_venue):
            venuenames = self.driver.find_elements(By.CSS_SELECTOR,self.list_venuenamescontainer_css)  # Re-fetch to avoid stale references
            self.cinroll()
            utilities.actionclick(self, venuenames[i])
            #"""This code finds the court name"""
            courtname = self.driver.find_elements(By.XPATH, self.list_courtnames_xpath)
            #This code will bring the last element of the table into focus
            if i == length_venue-1:
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", courtname[-1])


#"""gets the court ids from the web elements and saves in list"""
    def cinroll(self):
        courtid = self.driver.find_elements(By.XPATH, self.list_courtid_xpath)
        new_list = self.new_list + courtid
        for i in range(len(new_list)):
            element = new_list[i].get_attribute("data-targetcourtid")
            # print(element)
            self.element_id_list.append(element)

    #"""Makes a list of paths with distinct elements"""
    def listfull(self):
        self.element_id = list(set(self.element_id_list))
        for i in self.element_id:
            print(i)
        print(f"The total number of courts:", len(self.element_id))

    def hoverme(self):
        try:
            el_path = self.driver.find_element(By.XPATH,self.cell_hover_xpath)
            utilities.hover_at_pixel_offset(self,el_path,20,10)
        except:
            sleep(3)
            el_path = self.driver.find_element(By.XPATH, self.cell_hover_xpath)
            utilities.hover_at_pixel_offset(self, el_path, 20, 10)

########################################################################################################################

    def hovergamecell(self):
        try:
            sendthis = self.driver.find_element(By.XPATH, self.hoverbutton_gamecell_xpath)
            utilities.actionclick(self, sendthis)
        except:
            sleep(8)
            sendthis = self.driver.find_element(By.XPATH,self.hoverbutton_gamecell_xpath)
            utilities.actionclick(self,sendthis)

    def dpselecthomedivision(self,homeselectdivision):
        try:
            self.homedivision = self.driver.find_element(By.XPATH,self.dropdownselect_divisionselectorhome_xpath)
            hd = Select(self.homedivision)
            hd.select_by_visible_text(homeselectdivision)
        except:
            sleep(1)
            self.homedivision = self.driver.find_element(By.XPATH, self.dropdownselect_divisionselectorhome_xpath)
            hd = Select(self.homedivision)
            hd.select_by_visible_text(homeselectdivision)

    def dpselecthometeam(self,homeselectteam):
        try:
            self.hometeam = self.driver.find_element(By.XPATH,self.dropdownselect_teamselectorhome_xpath)
            ht = Select(self.hometeam)
            ht.select_by_visible_text(homeselectteam)
        except:
            sleep(1)
            self.hometeam = self.driver.find_element(By.XPATH, self.dropdownselect_teamselectorhome_xpath)
            ht = Select(self.hometeam)
            ht.select_by_visible_text(homeselectteam)

    def dpselectawayteam(self,awayselectteam):
        try:
            self.awayteam = self.driver.find_element(By.XPATH,self.dropdownselect_teamselectoraway_xpath)
            at = Select(self.awayteam)
            at.select_by_visible_text(awayselectteam)
        except:
            sleep(1)
            self.awayteam = self.driver.find_element(By.XPATH, self.dropdownselect_teamselectoraway_xpath)
            at = Select(self.awayteam)
            at.select_by_visible_text(awayselectteam)

    def btnadd(self):
        self.driver.find_element(By.XPATH,self.button_Add_xpath).click()