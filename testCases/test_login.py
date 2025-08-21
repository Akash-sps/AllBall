from selenium import webdriver
import pytest

from utilities.customLogger import LogGen
from utilities.readProperties import ReadConfig
from pageObjects.LoginPage import Login
from pageObjects.EventsPage import Events

class Test_001_ScheduleGame:
    baseURL = ReadConfig.getURL()
    username = ReadConfig.getusername()
    password = ReadConfig.getpassword()
    event_name = ReadConfig.geteventname()
    division = 'Female 5-10 elite'
    hometeam = 'ADAX KE (2/12)'
    awayteam = 'Fish We (1/12)'
    logger = LogGen.loggen()

    def test_gameSchedule(self,setup):
        self.logger.info("""This is the starting of the test case 1""")
        self.driver = setup
        self.driver.get(self.baseURL)
        self.lp = Login(self.driver)
        self.ev = Events(self.driver)
        self.lp.btnwebapp()
        self.logger.info("""This is the starting of the test case 1.2""")
        self.lp.btnleagueAdmin()
        self.driver.maximize_window()
        self.lp.setemail(self.username)
        self.lp.setpassword(self.password)
        self.logger.info("""This is the starting of the test case 1.3""")
        self.lp.btnsubmit()
        self.ev.eventlist(self.event_name)
        self.ev.singleeventoption()
        self.logger.info("""This is the end of test case""")
        self.ev.btneventscheduler()
        # self.ev.hoverme()
        self.driver.save_screenshot(".\\Screenshot\\"+"text_gameSchedule.png")
        # self.ev.tablescroll() #Use this to scroll the grid from left to right
        # self.ev.listfull() #Use this to get the full ist of courtIDs
        # self.ev.hovergamecell()
        # self.ev.dpselecthomedivision(self.division)
        # self.ev.dpselecthometeam(self.hometeam)
        # self.ev.dpselectawayteam(self.awayteam)
        # self.ev.btnadd()



