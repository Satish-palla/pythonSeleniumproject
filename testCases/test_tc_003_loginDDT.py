import time
from pageObjects.HomePage import Homepage
from pageObjects.loginPage import loginpage
from pageObjects.AccountRegistrationPage import AccountRegistrationPage
from utilities import XLutils
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen
import os

class Test_Login_DDT():
    baseURL = ReadConfig.getApplicationURL()
    logger = LogGen.loggen()  # Logger

    path = os.path.abspath(os.curdir)+"\\testData\\testdata1.xlsx"

    def test_login_ddt(self,setup):
        self.logger.info("**** Starting test_003_login_Datadriven *******")
        self.rows=XLutils.getRowCount(self.path,'Sheet1')
        lst_status=[]


        self.driver = setup
        self.driver.implicitly_wait(10)
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.hp = Homepage(self.driver)
        self.lp = Homepage(self.driver)
        self.ma = AccountRegistrationPage(self.driver)

        for r in range(2,self.rows+1):
            self.hp.select_myaccount()
            self.hp.click_loginpage()

            self.email=XLutils.readData(self.path,"Sheet1",r,1)
            self.password = XLutils.readData(self.path, "Sheet1", r, 2)
            self.lp = loginpage(self.driver)
            self.lp.setEmail(self.email)
            self.lp.setPassword(self.password)
            self.lp.click_login()
            time.sleep(3)
