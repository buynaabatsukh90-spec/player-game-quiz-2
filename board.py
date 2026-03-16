#2026012 Buyanaa B. Feb25
# sheriff
# deputy
# outlaw
# renegade class
# PLAYER class:   #  name health points(hp) shoot heal() is_alive()

import random

class Fighter:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def attack(self, enemy):
        damage = random.randint(1, 3)
        enemy.hp -= damage
        print(f"{self.name} {damage} damage add!")

    def heal(self):
        heal_amount = random.randint(1, 2)
        self.hp += heal_amount
        print(f"{self.name} {heal_amount} HP add!")

    def alive(self):
        return self.hp > 0

name1 = input("Player 1 name: ")
hp1 = int(input("Player 1 HP: "))

name2 = input("Player 2 name: ")
hp2 = int(input("Player 2 HP: "))

f1 = Fighter(name1, hp1)
f2 = Fighter(name2, hp2)

players = [f1, f2]

while f1.alive() and f2.alive():
    attacker = random.choice(players)
    defender = f1 if attacker == f2 else f2

    print(f"\n{f1.name}: {f1.hp} HP | {f2.name}: {f2.hp} HP")
    choice = input(f"{attacker.name} (attack/heal): ")

    if choice == "attack":
        attacker.attack(defender)
    elif choice == "heal":
        attacker.heal()
    else:
        print("No choose!")

print("\n=== GAME OVER ===")

if f1.alive():
    print(f"{f1.name} tied!")
elif f2.alive():
    print(f"{f2.name} tied!")
else:
    print("Tied!")


