from undetected_geckodriver import Firefox
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common import NoSuchElementException, ElementNotInteractableException
from selenium.webdriver.common.by import By
from real_random import (
    real_random,
    real_random_float
)
from time import time
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.actions.action_builder import ActionBuilder

""" 
    Function handles implicit waiting for website, else throws something
    Parameters:
    driver - 
"""
def implicitWait(driver):
    rng = real_random_float(0.0,2.0) ##generate random timeout number
    driver.implicitly_wait(rng)
    
"""
    Locates using name and inputs accordingly
"""
def locateAndInput(driver, nameIdentifier, input):
    usernameTextBox = driver.find_element(By.NAME, nameIdentifier)
    rng = real_random_float(0.0,1.0)
    ActionChains(driver).move_to_element(usernameTextBox).pause().click(usernameTextBox).perform()


"""
    Function handles login
    Parameters:

"""
def loginOperation(): 
    driver = Firefox()
    driver.get("https://instagram.com")
    implicitWait(driver)
    
    ###handle username input
    locateAndINput(driver, )
    
    
def main():
    loginOperation()

main()
    
