class BankAccount():

	def __init__(self, name, balance):
		self.name = name
		self.balance= balance

# Object creation

account1 = BankAccount("Srinivasu",60000)
account2 = BankAccount("Swanpa", 25000)

print(account1.name)
print(account1.balance)

print(account2.name)
print(account2.balance)