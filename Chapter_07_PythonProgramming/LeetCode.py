# This program takes a number as input and prints the corresponding grade based on the following criteria:
# A: 90-100 
# B: 80-89
# C: 70-79
# D: 60-69  
# F: Below 60



user_input = int(input("Enter a number: "))

if user_input > 100 or user_input < 0:
    print("Invalid input. Please enter a number between 0 and 100.")
elif user_input >= 90:
    print("You have scored an A grade")
elif user_input >= 80:
    print("You have scored a B grade")
elif user_input >= 70:
    print("You have scored a C grade")
elif user_input >= 60:
    print("You have scored a D grade")
else:
    print("You have scored a F grade")


