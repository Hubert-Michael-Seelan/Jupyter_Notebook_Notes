import random
import numpy as np
# # Exercise - 2

# # Q1. Leap Year Checker
# # Write a program that takes a year as input and checks if it is a leap year.

# def LeapYearChecker(year) :
#   if year % 4 == 0 :
#     print(f"{year} is Leap year")
#   else :
#     print(f"{year} is not a Leap year")
    
# LeapYearChecker(2000)    
# LeapYearChecker(2021)    
# LeapYearChecker(2025)    
# LeapYearChecker(2020)    

# # Q2. Grading System with Bonus
# # A student’s marks out of 100 are given. Apply rules:
# # If marks < 40 → Fail
# # If 40–59 → Pass
# # If 60–79 → Good
# # If 80+ → Excellent
# # Additionally, if marks are between 35–39, give a 5-mark bonus and recheck pass/fail.

# def StudentGrade(students_count):
#   grace_mark = 5
#   for i in range(students_count):
#     students_mark = int(input("Enter the Marks: "))
#     if students_mark <= 100 :
#       if 35 <= students_mark <= 39 :
#         students_mark += grace_mark
#         print(f"You Scored {students_mark} and you are pass")
#       elif students_mark >= 80 :
#         print(f"Excellent! You Scored {students_mark}")
#       elif students_mark >= 60 :
#         print(f"Good! You Scored {students_mark}")
#       elif students_mark >= 40 :
#         print(f"You Scored {students_mark}, you are pass")
#       else :
#         print(f"Sorry! You Failed Better luck next time")
#     else:
#       print("Mark is invalid")  
      
# StudentGrade(10)

# # Q3. Prime Numbers in a Range
# # Ask the user for a number n. Print all prime numbers between 1 and n.

# def PrimeNumber(number):
#   if number == 2: return 1
#   if number % 2 == 0 :
#     return 0
#   for i in range(3, number):
#     if number % i == 0 :
#       return 0
#   else :
#     return 1
  
# def SetOfPrimeNumbers(Numbers):
#   ListOfPrime = []
#   for num in Numbers:
#     result = PrimeNumber(num)
#     if result == 1 :
#       ListOfPrime.append(num)
#   return ListOfPrime
      
# NumList = [1, 3, 4, 6, 7, 8] 
# PrimeNumbers = SetOfPrimeNumbers(NumList)
# print(f"The Prime Numbers are {PrimeNumbers}")

# Q4. Star Pattern
# Print the following pattern using a for loop (for n=5):
# def StarPattern(number):
#   for n in range(1, number + 1):
#     print("*" * n)
  
# StarPattern(5)

# # Q5. Reverse a Number
# # Take a number from the user and print its reverse.
# # Example: Input → 1234, Output → 4321
# def ReverseNumber(number):
#   reversed_number = str(number)[::-1]
#   print(reversed_number)

# ReverseNumber(1234)

# # Q6. Guessing Game with Attempts
# # The program picks a random number between 1–20. The user has 5 chances to guess.
# # If guessed correctly → print “You win!”
# # If not guessed within 5 tries → print “You lose! Number was …”

# # def GuessNumber():
# #   random_number = random.randint(1, 20)
# #   number_guessed = int(input("Guess the Number: "))
# #   if random_number == number_guessed :
# #     print("You Win! you guessed the number")
# #   else :
# #     print(f"You Lose! The Number was {random_number}")
# # GuessNumber()

# def GuessNumber():
#   random_number = random.randint(1, 20)
#   attempts = 5
#   for i in range(attempts):
#     number_guessed = int(input("Guess the Number: "))
#     if random_number == number_guessed :
#       print("You Win! you guessed the number")
#       return
#     else :
#       print("Wrong Guess Try Again!")

#   print(f"You Lose! The Number was {random_number}") 
  
# GuessNumber()

# # def OddEven(number):
# #   if number % 2 == 0 :
# #     return 1 
# #   else :
# #     return 0 

# # condition = True
# # while condition == True :
# #   userInput = int(input("Enter the Number: "))
# #   result = OddEven(userInput)
# #   # result = PrimeNumber(userInput)
# #   if result == 1 :
# #     print("The Number is Prime")
# #   else :
# #     print("The Number is not a Prime")
# #   askUser = input("Do you want to continue? ")
# #   if askUser == "y" :
# #     condition = True
# #   else :
# #     condition = False
  
# # Q1: Default Arguments in Functions
# # Question:
# # Write a function calculate_bill(amount, tax=5, discount=0) that calculates the final bill amount:
# # amount = base price
# # tax = percentage tax (default 5%)
# # discount = percentage discount (default 0%)
# # Demonstrate the function with:
# # calculate_bill(1000)
# # calculate_bill(1000, tax=12)
# # calculate_bill(1000, discount=10)

# def calculate_bill(amount, tax = 5, discount = 0):
#   taxAmount = amount * tax // 100
#   amountWithTax = amount - taxAmount
#   FinalAmount =  amountWithTax - discount
#   print(f"The Amount is {FinalAmount} ")
  
# calculate_bill(1000)
# calculate_bill(1000, tax=12)
# calculate_bill(1000, discount=10)

# # Q2: Using *args
# # Question:
# # Write a function find_max(*args) that accepts any number of integers and returns the maximum value.
# # Example: find_max(10, 45, 32, 89, 4) → 89
# # Example: find_max(7, 2) → 7

# def find_max(*args):
#   maxNumber = max(args)
#   print(f"The Maximum Number is {maxNumber}")
  
# find_max(10, 45, 32, 89, 4)
# find_max(7, 2) 

# # Q3: Mixing Positional, Default, and *args
# # Question:
# # Define a function report_card(student_name, *marks, grade="Not Assigned") 
# # That: Always takes student_name
# # 	Accepts any number of marks using *marks
# # 	Has an optional parameter grade with default "Not Assigned"
# # Example usage:
# # report_card("Anita", 85, 90, 88)
# # report_card("Rahul", 70, 65, 80, grade="B")
# # Expected output:
# # Student: Anita
# # Marks: (85, 90, 88)
# # Grade: Not Assigned
# # Student: Rahul
# # Marks: (70, 65, 80)
# # Grade: B

# def report_card(student_name, *marks, grade="Not Assigned"):
#   print(f"Student: {student_name}")
#   print(f"Marks: {marks}")
#   print(f"Grade: {grade}")
  
  
# report_card("Anita", 85, 90, 88)
# report_card("Rahul", 70, 65, 80, grade="B")

# # Q4: Function Reusability Challenge
# # Question:
# # Write a program that calculates the average of numbers.
# # - First, write a function average_of_list(numbers) that takes a list and returns the average.
# # - Next, write another function class_average(*marks) that accepts any number of marks, stores them in a list, 
# #   and uses average_of_list to return the class average.
# # Note: class_average should in turn call average_of_list function.

# # Example usage:
# # print(average_of_list([10, 20, 30]))  # 20.0
# # print(class_average(80, 90, 100))     # 90.0

# def average_of_list(numbers):
#   sum = 0
#   length = len(numbers)
#   for num in numbers:
#     sum += num
  
#   mean = sum / length
#   return mean

# def class_average(*marks):
#   mean = average_of_list(marks)
#   return mean

# print(average_of_list([10, 20, 30])) 
# print(class_average(80, 90, 100))     

# date = "23-04-2020"
# year = date[-4:]
# month = date[3:5]
# print(year)
# print(month)


def PrimeNumber(num) :
  if num < 2 : return 0 
  if num == 2 : return 1
  if num % 2 == 0 : return 0
  for i in range(3, num) :
    if num % i == 0 :
      return 0
    
  return 1
    
def AllPrime(numbers) :
  PrimeNumbers = []
  for num in numbers :
    result = PrimeNumber(num)
    if result == 1 :
      PrimeNumbers.append(num)
  return PrimeNumbers
    

numbers = np.random.randint(1, 100, size = 30)
print(numbers)

PrimeNumbersList = AllPrime(numbers)
print(PrimeNumbersList)

