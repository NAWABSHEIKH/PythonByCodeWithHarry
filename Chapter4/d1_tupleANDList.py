fruits=[]
for i in range(7):
   fruit =input(f"Enter {i+1}. fruit name:")
   fruits.append(fruit)
print(fruits) 


#Sorting the marks of students
marks=[]
for i in range(6):
   mark=input(f"Enter student {i+1} marks:")
   marks.append(mark)
marks.sort()
print(marks)  

# sum of the numbers from the list
numbers=[]
for i in range(4):
   number=input(f"Enter number {i+1}: ")
   numbers.append(number)

sum=0
for j in range(len(numbers)):
    sum+=int(numbers[j])
print("Sum of the total numbers is:", sum)

#Count the number of zeroes in the tuple
a=(7,0,8,0,0,9)
print(a.count(0))


      