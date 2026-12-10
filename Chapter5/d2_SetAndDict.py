# 1. Translation Dictionary

# translation={
#     "ek": "one",
#     "do": "two",
#     "teen": "three"
# }

# word=input(f"Enter translation for ek,do,teen: {translation}")
# print(f"The translation for {word} is {translation[word]}")


#2. Check unique number using set.

# number=set()
# for i in range(8):
#    num=int(input(f"Enter number { i+1}: "))
#    number.add(num)
# print(f"The unique numbers are: {number}")

#3. Checking the type of data in set.
# a=set()
# a.add(18)
# a.add("18")
# print(a)

#Check the type of data in set.
# a=set()
# a.add(20)
# a.add("20")
# a.add(20.0)
# print(a)

dict={}

for i in range(4):
    name=input(f"Enter name as key {i+1}: ")
    language=input(f"Enter language as value {i+1}: ")
    dict[name]=language
print(f"The disctionary is: {dict}")




