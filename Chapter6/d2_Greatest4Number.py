#Greatest of 4 numbers
greatest = 0
for i in range(4):
    num = int(input(f"Enter number {i+1}: "))
    if(num >greatest):
        greatest =num
print(f"The greatest number is: {greatest}")

#Marks and Grade System
sum=0
fail=0
for i in range(3):
    num =int(input(f"Enter marks for subject {i+1}:"))
    if(num<33):
        fail=1
    sum+=num

average=0
if(fail!=1):
    print(f"The total marks is: {sum}")
    average=sum/3
    print(f"The average marks is: {average}")
else:
    print("You are fail")


if(average>40):
    print("You are pass")


#Grade system
grade=int(input(f"Enter you marks out of 100: "))
if(grade>=90 and grade<=100):
    print("Excellent")
elif(grade>=80 and grade<90):
    print("Very Good")
elif(grade>=70 and grade<80):
    print("Good")
elif(grade>=60 and grade<70):
    print("Average")    
elif(grade>=50 and grade<60):   
    print("Below Average")
elif(grade>=33 and grade<50):
    print("Poor")
elif(grade<33):
    print("Fail")    

    





                   
