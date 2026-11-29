import logging

from selenium.common import TimeoutException
from selenium.webdriver import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
logger = logging.getLogger(__name__)

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def find(self, locator):
        return self.driver.find_element(*locator)

    def click(self, locator):
        logger.debug(f"Click on {locator}")
        self.find(locator).click()

    def fill(self, locator, value):
        element = self.find(locator)
        element.click()
        element.send_keys(Keys.CONTROL + "a")
        element.send_keys(Keys.BACKSPACE)
        element.send_keys(value)

    def get_alert_text(self):
        alert = WebDriverWait(self.driver, 10).until(
            expected_conditions.alert_is_present()
        )
        return alert.text

    def accept_alert(self):
        self.driver.switch_to.alert.accept()

    def is_alert_visible(self):

        try:

            WebDriverWait(self.driver, timeout=10).until(

                expected_conditions.alert_is_present()

            )

            return True

        except TimeoutException:

            return False

