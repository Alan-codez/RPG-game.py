import random
import time
from dataclasses import dataclass
import os
import sys

################################
#           rogue.py!          #
# made by Alancodez_ on github #
#   or Alancodez in discord!   #
################################

@dataclass
class Player:
    hp: int
    hp_max: int
    money: int
    damage: int

    def win_money(self, amount: int):
        self.money += amount
        print(f"Congrats! You won {amount} money!")

    def heal(self, amount: int):
        self.hp += amount
        print(f"You have healed {amount} hp!")

    def take_damage(self, amount: int):
        self.hp -= amount
        print(f"Uh oh! You've received {amount} damage!")

    def attack(self, amount: int):
        m.take_damage(amount)

    def stats(self):
        print(f"""
        hp ~ {self.hp}
        money ~ {self.money}
        damage ~ {self.damage}""")


@dataclass
class Monster:
    mhp: int
    mdamage: int
    mgold: int

    def damage_player(self, amount: int):
        p.take_damage(amount)

    def take_damage(self, amount: int):
        self.mhp -= amount
        print(f"Great! Monster has received {amount} damage!")


p = Player(hp=100, money=0, damage=2, hp_max=100)
m = Monster(mhp=0, mdamage=0, mgold=0)
inventory = []
p.win_money(1000)


def adventure():
    print("Ready to attack!!")
    print(f"""Stats:
    > {m.mhp} hp
    > {m.mdamage} damage
    """)


def shop():
    while True:
        print("""
   Welcome to Reaper shop! 💰
   What do you want to buy?
   > 1 : Basic sword [15 damage] 100 gld
   > 2 : The smaligmator [30 damage] 300 gld
   > 3 : Terrabaletor : [45 damage] 650 gld
   > 4 : Excaliburg [100 damage] 1000 gld
   > 0 : Exit the shop""")
        choice = input("Choice : ")
        match choice:
            case "1":
                if p.money > 100:
                    print("Bought basic sword!")
                    p.damage = 15
                    p.money -= 100
                else:
                    print("Uh oh, we ran into an error! you probably have no cash!")
            case "2":
                if p.money > 300:
                    print("Bought Smaligmator!")
                    p.damage = 30
                    p.money -= 300
                else:
                    print("Uh oh, we ran into an error! you probably have no cash!")
            case "3":
                if p.money > 650:
                    print("Bought Terrabaletor!")
                    p.damage = 45
                    p.money -= 650
                else:
                    print("Uh oh, we ran into an error! you probably have no cash!")
            case "4":
                if p.money > 1000:
                    print("Bought 🔥EXCALIBURG!!")
                    p.damage = 100
                    p.money -= 1000
                else:
                    print("Uh oh, we ran into an error! you probably have no cash!")
            case "0":
                break


while True:
    print("""Welcome to rogue.py
what do you want to do?
> 1 : Adventure 
> 2 : Items list
> 3 : Shop""")
    choice = input("Choice: ")

    if choice == "1":
        m.mhp = random.randrange(75, 325)
        m.mdamage = random.randrange(3, 45)
        m.mgold = random.randrange(15, 120)

        while True:
            adventure()

            print("""What do you want to do?:
        > 1 : Attack
        > 2 : Block
        > 3 : Item
        """)
            subchoice = input("Choice: ")

            if subchoice == "1":
                m.take_damage(p.damage)
                print(f"Current monster hp is: {m.mhp}")

                attackrng = random.randrange(1, 4)
                input("Click to continue: ")
                print("Monster has decided to attack you!")

                if attackrng == 1:
                    print("Hell yeah! Monster missed the attack!")
                    input("Click to continue: ")
                else:
                    p.take_damage(m.mdamage)
                    print(f"The attack was successful and you received {m.mdamage} damage!")
                    input("Click to continue: ")

            elif subchoice == "2":
                pass

            elif subchoice == "3":
                pass

            else:
                print("Hey... you didn't choose anything 😔")

            if p.hp <= 0:
                print("You died!")
                break
            if m.mhp <= 0:
                print("Monster defeated!")
                amt = random.randrange(100,750)
                p.win_money(amt)
                print(f"won {amt} money! yay")
                break

    elif choice == "2":
        print(f"{inventory}")
        pass

    elif choice == "3":
        shop()
    else:
        print("Hey... you didn't choose anything 😔")
