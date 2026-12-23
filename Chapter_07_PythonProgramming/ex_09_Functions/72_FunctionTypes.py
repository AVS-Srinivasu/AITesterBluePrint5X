import math

max_value = max(3,22, 3,3,3,35454,452,253444,45.45454545454,0)
print(max_value)

min_value = min(3,22, 3,3,3,35454,452,253444,45.45454545454,0)
print(min_value)

# No Return Type and with Default Argument ( # positional argument)
def say_hello_default_arg(name="Pramod"):
    print("Hello", name.upper())


say_hello_default_arg("Dutta")
say_hello_default_arg()



# 4. Argument + return Type

def sum_of_two(a, b):
    return a + b


result = sum_of_two(4, 56)
print(result)


def sum_of_two_number_with_default(num1=100, num2=200):
    print("I will sum the two numbers!")
    return num1 + num2

result_with_default = sum_of_two_number_with_default()
print(result_with_default)