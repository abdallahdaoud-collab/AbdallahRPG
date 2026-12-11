# The imports go here
from Hero import Hero
from Rooms import Room
import random

def floor1a(userChoice):
    if userChoice == "yes":
       print("You've got the potion and stored it in your items")
       print(currentFloor2)
    elif userChoice == "no":
     print("You've left the potion where it belongs")
     print(currentFloor2)
    else:
        print("That's not an option")


def floor1b(userChoice):
    if userChoice == "left":
        print("You've got the potion and stored it in your items")
    elif userChoice == "right":
        print("You've left the potion where it belongs")
    else:
        print("That's not an option")


# Choices Variables for the Story goes here
floor1A = """Your on the very first floor of the big castle. 
You've seen a red potion that can restore your health.
Do you want to collect it? 
a: yes
b: no"""

floor1B = """Your on the very first floor of the big castle. 
You've seen two directions. One direction lead you to the monsters, 
and another one that leads you to the next floor. 
Which path do you choose?
a: left
b: right"""

floor1CA = """Your on the very first floor of the big castle. 
A big Monster Door Keeper is blocking the entrance to the second floor. 
What would you do? 
a: fight
b: find another entrance"""

floor1c_find_another_entrance = """After defeating the evil monster that lurks the first floor or 
after you choose to find another entrance if there was no evil monster that popped up at all,
you found another door that leads to the next floor, but there are two items laying down on 
the floor. one is a upgraded sword and another is a blue potion that restores your magic.
Which one would you choose? 
a: sword
b: potion"""

floor2A = """Your on the second floor. There is a stairway and a path. One that lead you up to
more items, and a path that leads you to monsters. Which one would you choose? (stairway/path)"""

floor2B = """Your on the second floor. There is three paths. But there is one that will lead 
you to the next floor and the others will lead you to monsters. which path do you choose? 
(A/B/C)"""

floor3a = """Your on the third floor. A big monster is blocking your way. 
What would you do? (fight it/find another path)"""

floor3a_find_another_path = """You find another path and there are three items. Two red potions and 
1 green potion that will restore your stamina. Want to collect it? (collect it/don't collect it)"""

floor3b = """Your on the third floor. You've found a treasure chest in a dead end of the 
third floor. Will you open it? (open/leave)"""

floor3c = """Your on the third floor. You see two paths. One that has snakes that will lose your health, but 
there's three red potions that will restore your health, and one that has piranhas in the water, but there's 
a bridge that you can cross the gap that filled with piranhas and get an upgraded sword. Which path would 
you take? (snakes/piranhas)"""

floor4a = """Your on the fourth floor. You've seen a green potion that restores your stamina. 
Want to collect it? (sure/not really)"""

floor4b = """Your on the fourth floor. A big monster is sleeping next to the door that leads to the next floor. 
You can fight it to earn a big amount of experience points, or walk quiety and go to the next floor. 
What would it be? (walk quietly/fight for experience)"""

floor5 = """Your on the fifth floor. There's a ogre in the way. Well there's no choice now but to 
fight it. If you don't want to fight it, you can always go to the next floor."""

floor6a = """Your on the sixth floor. There are bats in the way of this path. What would you do? 
(fight those bats/find another way)"""

floor6a_find_another_way_1 = """You've decided to find another way when there is a door to the next room that has other items. But there are 
three items on the floor. Once that's yet again another upgraded sword, a magic stone that gives you 100 more health, 
and five red potions that are just enough to survive the final fight against the dragon. What would you choose? 
(upgraded sword/magic stone/five red potions)"""

floor6a_find_another_way_2 = """You've decided to find another way when there is a door to the next room. But there are 
three items on the floor. Once that's a shield that can upgraded your defense, a magic crystal that gives you 100 more magic, 
and five blue potions that are just enough to fill up your stock on magic points. What would you choose? 
(upgraded sword/magic crystal/five blue potions)"""

floor6b = """Your on the sixth floor. There are four paths that has the color of red, blue, green, and yellow. 
All of them are random because you don't know where it will lead you 
unless you take the path. Spoiler Alert: One of them is a path with no monster Which path do you choose? (red/blue/green/yellow)"""

floor6c = """Your on the sixth floor. There is one path that lead you to a door and another that leads you to a chest. 
Which path do you choose? (door/chest)"""

floor7a = """Your on the seventh floor. You got a tap in the back by some person. Will you turn around or 
keep on walking? (turn around/keep walking)"""

floor7b = """Your on the seventh floor. There a riddle on the wall. If you can get it right then you'll get a butt load of 
items. But if you get it wrong, then you have to fight some monsters. The riddle goes "What runs but never walks, has a mouth but never talks?" 
What is it? (river/idk)"""

floor8a = """Your on the eighth floor. There are two enemies to fight. One that has 250 health in him that when defeated, you can get 
5 red, blue and green potions, and another that has 150 health in him that when defeated, you can get a defense upgrade. Which enemy 
would you fight. (250/150)"""

floor8b = """Your on the eighth floor. There's a witch that you can talk too. Want to talk 
to it? (talk to it/don't talk to it)"""

floor8c = """Your on the eighth floor. Random question. Which is better. Healing or Experience? (healing/experience)"""

floor9 = """Your on the ninth floor. There's a room where you can get a random set of items for the final boss. 
Do you want to go there? (go there/don't go there)"""

floor10 = """Your on the final floor. The end is so near and yet so far! All you got to do is to defeat the dragon and 
the city of Digner will be saved. Go forwards there's no time to waste!"""
# The Story of the game goes and name selection goes here.
print("""Welcome to the game! The city of Digner needs your help! 
A dragon is terrorizing the city and your the only one who can help defeat it! 
Are you ready to start the adventure? Type your name here:""")
mainCharacter = Hero(input())
mainCharacter.print_name()

# Floors of the big castle code goes here
firstFloor = Room(floor1A)
secondFloor = Room(floor2A)
# Random floor variables goes here
floors1 = [floor1A, floor1B, floor1CA]
floors2 = [floor2A, floor2B]


currentFloor1 = random.choice(floors1)
currentFloor2 = random.choice(floors2)
print(currentFloor1)


# Players choices on each floor event goes here.
userChoice = input().strip().lower()
floor1a(userChoice)
# Code for the choices goes here.

