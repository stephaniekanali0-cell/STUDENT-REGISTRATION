class Person:
    def __init__(self, name, email, phone_number):
        self.name = name
        self.email = email
        self.phone_number = phone_number

    def __repr__(self):
        return f"{self.__class__.__name__}(name={self.name!r}, email={self.email!r}, phone_number={self.phone_number!r})"

