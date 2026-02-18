# # #1.(i)  Write  a  Python  function  named  "circle_area"  
# # that  takes  the  radius  of  a  circle  as  a  parameter and returns the area of the circle. 
# # Use the formula: area = π * r^2. (Assume π ≈  3.14). Test the function with a radius of 4. (5 marks) 
def circle_area(radius):
    area=3.14 * radius **2
    return area
print( circle_area(4))
print(f"The circle area is {circle_area(4):.3f}")           # about functions

# #1.(iii) Write a Python function that takes two numbers as 
# # input and returns their sum, difference, product, and quotient.(5 marks) 
def number_alg(x,y):
    sum=x+y
    difference=x-y
    product=x*y
    quotient=x/y
    return sum   , difference , product , quotient
print(number_alg(10,2))
x=10
y=2
print(f"The sum of two numbers is { x + y}")
print(f"The difference of two numbers is { x - y}")
print(f"The product  of two numbers is { x * y}")
print(f"The quotient of two numbers is { x /y}")


 

# # 3(ii) Write a Python function named "grade_students" that takes a student's mark as input 
# # and returns their corresponding grade based on the following criteria: 
# # 90 or above: 'A' 
# # 80-89: 'B' 
# # 70-79: 'C' 
# # 60-69: 'D' 
# # Below 60: 'F' 
# # 3(iii) Test the function with a mark of 85. 
def grade_students(mark):
    if mark>=90 :
        return 'A'
    elif mark>=80 :
        return 'B'
    elif mark >70 :
        return 'C'
    elif mark>=60:
        return 'D'
    else :
        return 'F'
print( f" The student mark is 85 and grade is {grade_students(85)}")
print( f" The student mark is 23 and grade is {grade_students(23)}")

 
# 3 (iv)   Modify the "grade_students" function to handle the case where the input mark is not  a 
# valid number. If the input is not a number, the function should return 'Invalid Input'. Test the 
# function with both a valid mark and an invalid input (5 marks). 



# 3(v) Enhance the "grade_students" function to also provide a message along with the grade: 
#            'Excellent' for grades 'A' and 'B' 
#            'Good' for grade 'C' 
#            'Satisfactory' for grade 'D' 
#            'Needs Improvement' for grade 'F' 
#  (vi) The function should now return both the grade and the corresponding message.  Test  the   
# function with a mark of 78.
def grade_students(mark):
    if mark>=90 : 
        return 'A'  ,'Excellent'
    elif mark>=80 :
        return 'B'   , 'Excellent'
    elif mark >70 :
        return  'C' , 'Good'
    elif mark>=60:
        return 'D'   , 'Satisfactory'
    else :
        return 'F' , 'Needs Improvement'
print(grade_students(78)) 
print( f" The student mark is 23 and grade is {grade_students(23)}")   
    




 
#1.(ii) Given a list of integers [4, 7, 2, 9, 12, 15], 
# write a program using a for loop to find the sum of all odd numbers and print the result. 
num= [ 4, 7 , 2 , 9 , 12 , 15]
for n in num:
    if n % 2!=0 :
      print(n) 
total = sum(n for n in num if n % 2!= 0)
print('The sum of all odd numbers is ', total)




#  2. (i). Given the following students details and marks: Enter these details from the keyboard 
# (  Student name=Gloria Arinda, Student Number= SEP23/BCS/088U/F, Programming=90, Data 
# Science= 87,Computer applications=77). Calculate the average mark and print the answer in 3 
# decimal places.  Display full details of the student 

Student_name= input('Enter Student name:')
Student_Number=input('Enter Student number:')
Programming=float(input('Enter  Programming marks:'))
Data_Science=float(input('Enter Data science marks:'))
Computer_applications=float(input('Enter  Computer application marks:'))
avarage_mark=(Programming + Data_Science + Computer_applications )/3
print('Student_name:' , Student_name)
print('Student_Number:',Student_Number)
print('Programming:',Programming)
print('Computer_applications:',Computer_applications)
print(f' The avarage_mark is{avarage_mark:.3f}')
  


# #2. (ii)  A car's miles per gallon can be calculated with the following formula. Write a program 
# that asks the user for the number of miles driven and gallons used. It should calculate the car's 
# miles-per-gallons-used and display the result MPG = milesDriven / gallonsOfGasUsed (10 
# marks  
milesDriven = float(input('enter miles driven'))  
gallongasused=float(input('enter gallons used'))
mpg= milesDriven / gallongasused
print(f"The MPG is { mpg:.2f}")



# 2. (iii) Write a Python program to print all the numbers from 1 to 100 that
#  are not divisible by 2   
for number in range(1 , 101):
      if number % 2!=0:
            print (number)

                       


 
 
