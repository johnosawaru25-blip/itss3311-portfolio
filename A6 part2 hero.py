import re
import random



name_pattern = r"[A-Za-z]+"
code_pattern = r"^[A-za-z]{3}+[0-9]{3}" 


def create_hero(name, role="Warrior"):
    return f"{name} the {role}"

def roll_damage(weapon, bonus=0):
    # roll once so the message and total match this part was also tricky
    base = random.randint(1, 10)   
    total = base + bonus
    # base = random.randint(1, 10)   
    return f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
 
 
def level_up(current_level, xp_earned=50):
    # trickiest part: XP needed grows with level (level 3 needs 300 XP)
    if xp_earned >= current_level * 100:
        return current_level + 1
    return current_level

def is_valid_name(name):
    return bool(re.fullmatch(name_pattern,name))

def is_valid_id(code):
    return bool(re.fullmatch(code_pattern,code))

def is_valid_email(email):
    return bool(re.fullmatch(code_pattern,email)) 

name = input("Enter hero name: ")
while name != name_pattern:
    print("invalid name-- letters and spaces only. Try again")
name = input("Enter hero name: ")  

#checked if hero_py was a file
try:
    with open("hero_01.txt", "r") as f:
        print("saved hero found",f.read())
except FileNotFoundError:
    print("No saved hero found. Let's create one")


pattern = r"^[a-zA-z]$"

if re.match(pattern,name):
       print()
else:
    print("Invalid name -- letters and spaces only try again") 
