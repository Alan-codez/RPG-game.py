# ROGUE.PY AI ENHANCED VERSION
import random
import time
from dataclasses import dataclass
import os
import sys

# ───────────────────────────────
#         rogue.py AI+ Edition   
#   Enhanced visuals & polish
# ───────────────────────────────

@dataclass
class Player:
    hp: int
    hp_max: int
    money: int
    damage: int

    def win_money(self, amount: int):
        self.money += amount
        print(f"💰  You won {amount} gold!")

    def heal(self, amount: int):
        self.hp = min(self.hp + amount, self.hp_max)
        print(f"❤️  You healed {amount} HP.")

    def take_damage(self, amount: int):
        self.hp -= amount
        print(f"💥  You took {amount} damage!")

    def attack(self, amount: int):
        m.take_damage(amount)

    def stats(self):
        print(f"""
📜  Player Stats:
   ❤️  HP: {self.hp}/{self.hp_max}
   💰  Gold: {self.money}
   ⚔️  Damage: {self.damage}
        """)


@dataclass
class Monster:
    mhp: int
    mdamage: int
    mgold: int

    def damage_player(self, amount: int):
        p.take_damage(amount)

    def take_damage(self, amount: int):
        self.mhp -= amount
        print(f"🗡️  Monster took {amount} damage!")


p = Player(hp=100, money=0, damage=2, hp_max=100)
m = Monster(mhp=0, mdamage=0, mgold=0)
inventory = []

# Starting money
p.win_money(1000)


def adventure():
    print("\n⚔️  Ready for battle!")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(f"👹  Monster: {m.mhp} HP | {m.mdamage} Damage")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━")


def shop():
    while True:
        print("""
🏪 ── Reaper Shop ─────────────────
What do you want to buy?
  1️⃣  Basic Sword [+15 dmg]     💰 100 gold
  2️⃣  Smaligmator [+30 dmg]     💰 300 gold
  3️⃣  Terrabaletor [+45 dmg]    💰 650 gold
  4️⃣  🔥 Excaliburg [+100 dmg]   💰 1000 gold
  0️⃣  Exit shop
──────────────────────────────────
""")
        choice = input("Choice: ")
        match choice:
            case "1":
                if p.money >= 100:
                    print("🗡️  You bought the Basic Sword!")
                    p.damage = 15
                    p.money -= 100
                else:
                    print("❌  Not enough gold.")
            case "2":
                if p.money >= 300:
                    print("⚔️  You bought the Smaligmator!")
                    p.damage = 30
                    p.money -= 300
                else:
                    print("❌  Not enough gold.")
            case "3":
                if p.money >= 650:
                    print("⚒️  You bought the Terrabaletor!")
                    p.damage = 45
                    p.money -= 650
                else:
                    print("❌  Not enough gold.")
            case "4":
                if p.money >= 1000:
                    print("🔥  You obtained the legendary Excaliburg!")
                    p.damage = 100
                    p.money -= 1000
                else:
                    print("❌  Not enough gold.")
            case "0":
                print("👋  Leaving shop...")
                break
            case _:
                print("❓  Invalid choice.")


while True:
    print("""
╔════════════════════════════╗
   🎮 Welcome to rogue.py 🎮
╚════════════════════════════╝
What do you want to do?
  1️⃣  Adventure
  2️⃣  Item list
  3️⃣  Shop
──────────────────────────────
""")
    choice = input("Choice: ")

    if choice == "1":
        m.mhp = random.randrange(75, 325)
        m.mdamage = random.randrange(3, 45)
        m.mgold = random.randrange(15, 120)

        while True:
            adventure()

            print("""
Actions:
  1️⃣  Attack
  2️⃣  Block
  3️⃣  Use item
""")
            subchoice = input("Choice: ")

            if subchoice == "1":
                m.take_damage(p.damage)
                print(f"🩸  Monster's remaining HP: {m.mhp}")

                attackrng = random.randrange(1, 4)
                input("⏩  Press Enter to continue...")
                print("👹  The monster prepares to attack...")

                if attackrng == 1:
                    print("💨  The monster missed!")
                    input("⏩  Continue...")
                else:
                    p.take_damage(m.mdamage)
                    print(f"💢  You took {m.mdamage} damage.")
                    input("⏩  Continue...")

            elif subchoice == "2":
                print("🛡️  You brace yourself for the attack...")
                input("⏩  Continue...")

            elif subchoice == "3":
                print("🎒  Inventory system coming soon...")
                input("⏩  Continue...")

            else:
                print("❓  Invalid choice.")

            if p.hp <= 0:
                print("💀  You died!")
                break
            if m.mhp <= 0:
                print("🏆  Monster defeated!")
                amt = random.randrange(100, 750)
                p.win_money(amt)
                print(f"💰  You looted {amt} gold.")
                break

    elif choice == "2":
        print("🎒  Inventory:", inventory)

    elif choice == "3":
        shop()

    else:
        print("❓  Invalid choice.")
