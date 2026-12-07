import logging

import pytest
from faker import Faker

from data.contact_dataset import INVALID_CONTACT_FIELDS
from models.contact import Contact
from pages.add_contact_page import ContactPage

fake = Faker()
logger = logging.getLogger(__name__)


# 1. Добавлен аргумент phone в функцию и передан в Contact()
@pytest.mark.parametrize(
    "phone",
    [
        fake.numerify("05########"),  # 10 цифр (минимум)
        fake.numerify("05#############"),  # 15 цифр (максимум)
    ]
)
def test_add_contact_parametrized_phone(authentication, phone):
    logger.info("test_add_contact_parametrized_phone")
    contact_page = ContactPage(authentication)

    contact = Contact(
        name=fake.first_name(),
        last_name=fake.last_name(),
        phone=phone,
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


@pytest.mark.parametrize("field_name, invalid_value, expected_error", INVALID_CONTACT_FIELDS)
def test_add_contact_invalid_fields_negative(authentication, field_name, invalid_value, expected_error):
    logger.info(f"test_add_contact_invalid_fields_negative: {field_name}={invalid_value}")
    contact_page = ContactPage(authentication)

    # Базовые валидные данные для всех полей
    contact_data = {
        "name": fake.first_name(),
        "last_name": fake.last_name(),
        "phone": fake.numerify("05#########"),
        "email": fake.email(),
        "address": fake.street_address(),
        "description": fake.sentence(nb_words=2)
    }

    # Перезаписываем проверяемое поле невалидным значением из датасета
    contact_data[field_name] = invalid_value
    contact = Contact(**contact_data)

    contact_page.create_contact_steps(contact)

    assert contact_page.is_alert_visible()
    assert expected_error.strip() in contact_page.get_alert_text()

    contact_page.accept_alert()



