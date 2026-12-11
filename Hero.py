# imports goes here
import random
# Players status goes here
class Hero:
    def __init__(self,name):
        self.name = name
        self.health = 100 
        self.magic = 50
        self.stamina = 75
        self.minAttack = 5
        self.maxAttack = 10
# The players name that will be printed goes here.
    def print_name(self):
        print(f'Onwards {self.name}!')

    def attack(self,target):
        
        hitAmount=random.randint(self.minAttack,self.maxAttack)
        target.hurt(hitAmount)

# Leveling up the status will go here.
    def levelUp(self):
        self.maxAttack+=5

    



