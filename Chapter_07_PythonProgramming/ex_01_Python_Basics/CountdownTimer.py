#To write a Python program that displays a countdown from 10 to 1 on the same line using \r

import time

for i in range(10, 0, -1):
    print(i, end='\r')
    time.sleep(1)
print("Time's up!")

