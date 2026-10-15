import faker


def name():
    fake = faker.Faker()
    return fake.name()