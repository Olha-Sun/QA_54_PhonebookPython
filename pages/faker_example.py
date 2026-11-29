from enum import unique

from faker import Faker

fake = Faker()

print(fake.first_name())
print(fake.last_name())
print(fake.email())
print(fake.street_address())
print(fake.numerify("05############"))
print(fake.sentence())
print(fake.unique.email())

