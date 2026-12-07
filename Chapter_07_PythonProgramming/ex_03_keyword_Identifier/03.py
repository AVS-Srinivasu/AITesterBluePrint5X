print("Enter the year to check if it is a leap year or not")
year = int(input())
# Write your solution here
if (year%4==0 and year%100!=0 )or (year %400==0):
    print("The given year "+str(year) +" is Leap Year!")
else: 
    print("The given year "+str(year)+ " is not a Leap Year") 

