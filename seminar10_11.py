# Rectangle sides
length=8
width=4
# Calculate  perimeter and area
perimeter=2 * (length+width)
area=length * width
# Print the result 
print("Perimeter of rectangle:",perimeter)
print("Area of rectangle;",area)


# Celsius to Fahrenheit
celsius = 25
fahrenheit =(celsius * 9/5) + 32 
print(f"{celsius}°C is {fahrenheit}℉") 
# Fahrenheit to Celsius
fahrenheit2 = 77
celsius2 = (fahrenheit2 - 32) * 5/9
print(f"{celsius}°C is {fahrenheit}℉")  
print(f"{fahrenheit2}℉ is {celsius}°C")


# Set a two-digit number
number = 47
# Get tens and ones 
tens = number // 10
ones = number % 10
# Print separately 
print ("Tens digit:", tens)
print ("Ones digit:", ones)


# Ask student name and score
name = input("Enter student's name: ")
score = float (input ("Enter test score (0-100): "))
# Decide pass/fail and assign grade
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grande = "F"
# Pass/Fail decision
if score >= 60:
    result = "Pass"
else:
    result = "Fail"
# Print results
print(f"{name} scored {score} and got grade {grade}.Result: {result}"
