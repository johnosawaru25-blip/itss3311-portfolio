

#  Name: Aisosa Osawaru
# # Date: October 5, 2026
# # # Description: create a hero.
# AI was used for hints
 
import random
 
 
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
 
 
playing = True
while playing:
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("4) ")
    print("Q) Quit")
    choice = input("Choose an option: ")
 
    if choice == "1":
        name = input("Enter hero name: ")
        default_role = input("Use default role (Warrior)? (Y/N): ")
        if default_role.upper() == "Y":
            print(create_hero(name), "has entered the realm!")
        else:
            role = input("Enter role: ")
            print(create_hero(name, role), "has entered the realm!")
 
    elif choice == "2":
        weapon = input("Enter weapon: ")
        default_bonus = input("Use default bonus (0)? (Y/N): ")
        if default_bonus.upper() == "Y":
            print(roll_damage(bonus))
        else:
            bonus = int(input("Enter bonus: "))
            print(roll_damage(weapon, bonus))
 
    elif choice == "3":
        current_level = int(input("Enter current level: "))
        default_xp = input("Use default XP gain (50)? (Y/N): ")
        if default_xp.upper() == "Y":
            new_level = level_up(current_level)
        else:
            xp = int(input("Enter XP earned: "))
            new_level = level_up(current_level, xp)
        if new_level > current_level:
            print(f"Level up! You are now level {new_level}.")
        else:
            print(f"Not enough XP to level up. Still level {new_level}.")
 
    elif choice.upper() == "Q":
        print("Farewell, adventurer!")
        playing = False