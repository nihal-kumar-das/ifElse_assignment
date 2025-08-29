# Question 1
unit = int(input("Enter your unit to calculate electricity bill = "))

if (unit <= 100):
    print("NO CHARGES")
elif (unit >=101 and unit <=200):
    unit2= unit-100
    print(f"1. CHARGES ARE =",unit2*5)
elif (unit >= 201):
    unit2 = 100*5
    unit3 = unit-200
    print(f"1. CHARGES ARE = ",unit2 + (unit3*10))
else:
    print("1. INVALID GIVEN UNIT")

# QUESTION 2
percentage = input("Enter your percentage = ")

if(percentage>'90'):
    print("CONGRATULATIONS YOU GOT GRADE 'A' ")
elif (percentage > '80' and percentage <= '90'):
    print("2. CONGRATULATIONS YOU GOT GRADE 'B' ")
elif(percentage >= '60' and percentage <= '80'):
    print("2. CONGRATULATIONS YOU GOT GRADE 'C' ")
else:
    print("2. BETTER LUCK NEXT TIME YOU GOT GRADE 'D' ")

# QUESTION 3
first_person = int(input("Enter the age of the First Person = "))
second_person = int(input("Enter the age of the Second Person = "))
third_person = int(input("Enter the age of the Third Person = "))
fourth_person = int(input("Enter the age of the Fourth person = "))
if (first_person < second_person and first_person < third_person and first_person < fourth_person):
    print("3. First Person is the youngest")
elif(second_person < first_person and second_person < third_person and second_person < fourth_person):
    print("3. Second Person is the youngest")
elif(third_person < first_person and third_person < second_person and third_person < fourth_person):
    print("3. Third Person is the youngest")
else:
    print("3. Fourth Person is the youngest")

# QUESTION 4
time_period = int(input("Enter your Year of Service = "))
salary = int(input("Enter your Salary Amount = "))
if (time_period > 10):
    bonus = salary * 0.10
    salary = salary + bonus
    print(f"4. Your net bonus amount =  ",salary)
elif (time_period >= 6 and time_period <= 10):
    bonus = salary * 0.08
    salary = salary + bonus
    print(f"4. Your net bonus amount = ",salary)
else:
    bonus = salary * 0.05
    salary = salary + bonus
    print(f"4. Your net bonus amount = ",salary)

# QUESTION 5
first_value = int(input("Enter the First Value = "))
second_value = int(input("Enter the Second Value = "))
third_value = int(input("Enter the Third Value = "))
if (first_value >= second_value and first_value <= third_value) or (first_value >= third_value and first_value <= second_value):
    print(f"5. First value is the second largest = ",first_value)
elif(second_value >= first_value and second_value <= third_value) or (second_value >= third_value and second_value <= first_value):       
    print(f"5. Second Value is the second largest = ",second_value)
else:
    print(f"5. Third value is the second largest = ",third_value)

# OUESTION 6
marked_price = int(input("Enter the Marked Price = "))
if (marked_price > 10000):
    discount_price = marked_price * 0.20
    marked_price = marked_price - discount_price
    print(f"6. Discounted price on your amount = ",marked_price)
elif(marked_price > 7000 and marked_price <= 10000):
    discount_price = marked_price * 0.15
    marked_price = marked_price - discount_price
    print(f"6. Discounted price on your amount = ",marked_price)
else:
    discount_price = marked_price * 0.10
    marked_price = marked_price - discount_price
    print(f"6. Discounted price on your amount = ",marked_price)

# QUESTIONS 7
english = int(input("Enter the marks of English = "))
math_and_science = int(input("Enter the marks of Math and English = "))
social_studies = int(input("Enter the marks of Social Studies = "))
if (english > 80 and math_and_science >80 and social_studies > 80):
    print("7. Science stream have been allotted")
elif (english > 80 and math_and_science > 50):
    print("7. Commerce stream have been allotted")
elif (english > 80 and social_studies > 80):
    print("7. Humanties stream have been allotted")
else:
    print("7. Stream not allotted")

# QUESTON 8
number = int(input("Enter a number = "))
if (number % 5 == 0 ):
    print("8. Hello")
else:
    print("8. Bye")

# QUESTION 9
number = int(input("Enter a number = "))
last_digit = number % 10
if (last_digit % 3 ==0):
    print(f"9. Enter number is {number} and the last digit is {last_digit}")
    print("   Last digit of given number is divisible by 3")
else:
    print(f"9. Enter number is {number} and the last digit is {last_digit}")
    print("   last digit of given number is not divisible by 3")

# QUESTION 10
number = int(input("Enter the number = "))
if(number >= 100 and number <= 999):
    print(f"10. {number}- This is three digit number")
else:
    print(f"10. {number} -This is not three digit number")

