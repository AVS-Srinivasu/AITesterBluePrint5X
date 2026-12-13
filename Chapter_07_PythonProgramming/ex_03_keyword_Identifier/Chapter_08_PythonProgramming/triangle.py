a = float(input("Enter the length of side a: "))
b = float(input("Enter the length of side b: "))
c = float(input("Enter the length of side c: "))        

if a==b and b==c:
    print("The triangle is equilateral.")

    if a==b or b==c or a==c:
        print("The triangle is isosceles.")

        if a!=b and b!=c and a!=c:      
            print("The triangle is scalene.")

            