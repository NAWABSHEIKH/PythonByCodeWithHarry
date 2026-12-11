# i want to print the follwing pattern in python
# Z but in * format you can use the n=5
# * * * * * 
#       *   
#     *     
#   *       
# * * * * * 


for i in range(1,6):
    for j in range(1,6):
        if(i==1 or i==5 or i+j==6):
            print("*", end=" ")
        else:
            print(" ",end=" ")  
    print()  

 

# *     
# * *   
# * * * 

for i in range(3):
    for j in range(3):
        if(j<=i):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()  


# * * * 
# *   * 
# * * * 


for i in range(3):
    for j in range(3):
        if(i==0 or i==2 or j==0 or j==2):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()


'''
     *
   * * *
 * * * * *            
'''

for i in range(5):
    for j in range(4,i-1,-1):
        print(" ",end=" ")
    for k in range(1,i+1):
        print("*",end=" ")
    for l in range(2,i+1):
        print("*",end=" ")
    print()        

        
   













