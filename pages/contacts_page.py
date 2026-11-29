import logging
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By


from pages.base_page import BasePage
logger=logging.getLogger(__name__)

class ContactsPage(BasePage):

    CONTACTS_LINK = (By.CSS_SELECTOR, "[href='/contacts']")
    CONTACTS_CARDS=(By.CLASS_NAME,"contact-item_card__2SOIM")
    BUTTON_EDIT = (By.XPATH,"//button[text()='Edit']")
    EDIT_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Name']")
    EDIT_LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Last Name']")
    EDIT_PHONE_INPUT = (By.CSS_SELECTOR, "input[placeholder='Phone']")
    EDIT_EMAIL_INPUT = (By.CSS_SELECTOR, "input[placeholder='email']")
    EDIT_ADDRESS_INPUT = (By.CSS_SELECTOR, "input[placeholder='Address']")
    EDIT_DESCRIPTION_INPUT = (By.CSS_SELECTOR, "input[placeholder='desc']")
    EDIT_SAVE_BUTTON = (By.XPATH, "//button[text()='Save']")
    DETAILS_CARD = (By.CLASS_NAME, 'contact-item-detailed_card__50dTS')
    BUTTON_REMOVE = (By.XPATH, "//button[.='Remove']")

    def open_contacts_list(self):
        self.click(self.CONTACTS_LINK)
        WebDriverWait(self.driver, 10).until(EC.url_contains("/contacts"))
        time.sleep(1)

    def get_contact_cards_number(self):
        return len(self.driver.find_elements(*self.CONTACTS_CARDS))

    def contact_cards_visible(self,phone):
        locator = self.get_card_locator(phone)
        element = WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(locator))
        return element.is_displayed()

    def open_contact_details_card(self, phone):
        logger.info(f"Opening contact details card: {phone}")
        self.click(self.get_card_locator(phone))

    @staticmethod
    def get_card_locator(phone):
        return By.XPATH, f"//h3[text()='{phone}']"

    def open_edit_mode(self):
        logger.info("Opening edit mode")
        self.click(self.BUTTON_EDIT)

    def set_edit_mode(self,locator,value):
        self.fill(locator,value)

    def submit_edit(self):
        logger.info("Submitting edit form")
        self.click(self.EDIT_SAVE_BUTTON)
        WebDriverWait(self.driver, 10).until(
            EC.invisibility_of_element_located(self.EDIT_SAVE_BUTTON)
        )

    def contact_name_for_phone(self, phone):
        card=self.find((By.CSS_SELECTOR,".contact-item-detailed_card__50dTS h2"))
        return card.text.split()[0]

    def contact_last_name_for_phone(self):
        card = self.find((By.CSS_SELECTOR, ".contact-item-detailed_card__50dTS h2"))
        return card.text.split()[1]

    def details_contact_email(self):
        card = self.find(self.DETAILS_CARD)
        return card.text.split()[1]

    def contact_email(self):
        card = self.find(self.DETAILS_CARD)
        return card.text.split()[3]

    def remove_current_contact(self):
            logger.info("Removing current contact")
            count_before = self.get_contact_cards_number()
            self.click(self.BUTTON_REMOVE)
            WebDriverWait(self.driver, 10).until(
                lambda d: len(d.find_elements(*self.CONTACTS_CARDS)) == count_before - 1
            )

    def open_first_contact(self):
            cards = WebDriverWait(self.driver, 10).until(
                EC.presence_of_all_elements_located(self.CONTACTS_CARDS)
            )
            cards[0].click()

    def remove_all_contacts(self):
            logger.info("Removing all contacts")
            while self.get_contact_cards_number() > 0:
                self.open_first_contact()
                self.remove_current_contact()





