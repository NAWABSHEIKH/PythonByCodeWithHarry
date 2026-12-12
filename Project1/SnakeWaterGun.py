import random

game=["snake","water","gun"]

person1=random.randint(0,2)
person2=random.randint(0,2)

if((game[person1] == "snake" and game[person2] == "water")or(game[person1] == "gun" and game[person2] == "snake")):
    print(f"person1 has {game[person1]} and person2 has {game[person2]}. Hence person1 wons!!!")
elif((game[person1] == "snake" and game[person2] == "gun") or (game[person1] == "water" and game[person2] == "gun")or(game[person1] == "gun" and game[person2] == "water")):
    print(f"person1 has {game[person1]} and person2 has {game[person2]}. Hence person2 wons!!!")
elif(game[person1] == "water" and game[person2] == "snake"):
     print(f"person1 has {game[person1]} and person2 has {game[person2]}. Hence person2 wons!!!")
elif(game[person1] == game[person2]):
     print(f"person1 has {game[person1]} and person2 has {game[person2]}. Hence Match draw!!!")     
else:
     print(f"person1 has {game[person1]} and person2 has {game[person2]}. Something specious!!!")        


