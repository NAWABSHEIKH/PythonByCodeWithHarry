from datetime import date

person=input("Enter your name:")
print(f"Hi {person}, \n\t Good Afternoon")

letter='''
    Dear <|Name|>,
    You are selected!
    <|Date|>    
'''
print(f"{letter.replace('<|Name|>', person).replace('<|Date|>', str(date.today()))}")

searchCharacter="Hi Nawab, Good  Afternoon Dear Nawab, You are selected! 2026-12-09"
print(searchCharacter.find("Selected".casefold()))





