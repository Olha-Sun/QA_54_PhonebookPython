import logging
import random
import pytest
from faker import Faker

from data.contact_dataset import INVALID_CONTACT_FIELDS
from models.contact import Contact
from pages.add_contact_page import ContactPage

fake = Faker()
logger = logging.getLogger(__name__)


@pytest.mark.parametrize(
    "phone",
    [
        fake.numerify("05#########"),
       ""
    ]
)
def test_add_contact_success_all_req_fields(authentication):
    logger.info("test_add_contact_success_all_req_fields")
    contact_page = ContactPage(authentication)

    contact = Contact(
        name=fake.first_name(),
        last_name=fake.last_name(),
        phone=fake.numerify("05#########"),
        email="",
        address=fake.street_address(),
        description=""
    )

    contact_page.create_contact_steps(contact)

    assert contact_page.contact_card_visible(contact.phone)


def test_add_contact_success_all_req_fields(authentication):
    logger.info("test_add_contact_success_all_req_fields")
    contact_page = ContactPage(authentication)

    contact = Contact(
        name=fake.first_name(),
        last_name=fake.last_name(),
        phone=fake.numerify("05#########"),
        email="",
        address=fake.street_address(),
        description=""
    )

    contact_page.create_contact_steps(contact)

    assert contact_page.contact_card_visible(contact.phone)

@pytest.mark.parametrize(INVALID_CONTACT_FIELDS)

def test_add_contact_empty_phone_negative(authentication, phone, email):
    logger.info("test_add_contact_empty_phone_negative")
    contact_page = ContactPage(authentication)

    contact = Contact(
        name=fake.first_name(),
        last_name=fake.last_name(),
        phone="",
        email=fake.email(),
        address=fake.street_address(),
        description=fake.sentence(nb_words=2)
    )

    contact_page.create_contact_steps(contact)

    assert contact_page.is_alert_visible()
    assert "Phone number must contain only digits" in contact_page.get_alert_text()

    contact_page.accept_alert()


