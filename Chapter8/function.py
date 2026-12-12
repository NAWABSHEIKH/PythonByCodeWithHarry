def find_largest(a,b,c):
    if(a>b and a>c):
        print("a is the largest")
    elif(b>a and b>c):
        print("b is the largest")
    else:
        print("c is the largest")

find_largest(10, 20, 15)


def farenheit(c):
    f=c * 1.8 +32
    return f

result = farenheit(37)
print(result)

sum=0
def natural(n):
   if(n==1):
      return 1
   return n+natural(n-1)

print(natural(10))


def star(n):
    if(n==0):
        return

    if(n>0):
        for i in range(n):
            print("*"*n); 
            return star(n-1)     

star(3)   


            

    





 