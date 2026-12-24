num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operator = input("Enter the Operator ( + , - , * , / : ")

match operator:
     case '+':
          print(num1 + num2)

     case '-':
          print(num1 - num2)

     case '*':
          print(num1 * num2)

     case '/':
            if num2 == 0:
                print("Division by Zero Error")
            else:
                print(num1 / num2)