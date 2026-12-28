class CellPhone():
    model:None
    def __init__(self):
        print("I will be called when object is created")
    def talk(self):
        print("Talk...Talk...Talk")

samsung1 = CellPhone()
samsung1.talk()

samsung1.model="A36"
print(samsung1.model)

samsung2 = CellPhone()
samsung2.model ="M32"
print(samsung2.model)

