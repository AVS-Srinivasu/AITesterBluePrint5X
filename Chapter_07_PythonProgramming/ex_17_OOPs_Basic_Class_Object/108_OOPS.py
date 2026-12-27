class Person:
    # Attribute
    name = None
    id = None
    age = None
    height = None
    gender = None
    phone_no = None
    address = None
    email = None

    # Behaviour
    def talk(self):
        print("Hello")

    def eat(self):
        print("Hello")

    def doCodingQueston(self):
        print("Hello")


amit_obj_ref = Person()

# Person() creates an object. amit_obj_ref refers to it.
amit_obj_ref.name = "Amit"
amit_obj_ref.id = 101       
amit_obj_ref.age = 34
amit_obj_ref.height = 5.9
amit_obj_ref.gender = "Male"
amit_obj_ref.phone_no = 1234567890
print(amit_obj_ref)
