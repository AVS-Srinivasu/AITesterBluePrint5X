
import ast


point = input("Enter a point (e.g., (100, 21)): ")
point = ast.literal_eval(point)


match point:
    case (0, 0):
        print("Origin")
    case (0, y):
        print("Y-axis:", y)
    case (x, 0):
        print("X-axis:", x)
    case (x, y):
            print("Point:", x, y)
    case _:
            print("Invalid point")
    
# Here, x and y capture values from the tuple.