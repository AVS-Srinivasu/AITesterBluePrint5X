# direct constructor
# usage of constructor in python

class MobilePhone:
    model : None

# Default Constructor
    def __init__(self):
        print("I will be called, when Obj is created!")


    def talk(self):
        print("Talk")

iphone = MobilePhone()
iphone.talk()

iphone.model = "Iphone 14"
print(iphone.model)

iphone2 = MobilePhone()
iphone2.model = "Iphone 15"
print(iphone2.model)