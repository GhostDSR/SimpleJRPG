import random
import time

class Character:
    def __init__(self, name, hp, attack, defense):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.defense = defense

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, damage):
        # Damage formula: (Attack - Defense) + Random variance
        actual_damage = max(1, damage - (self.defense // 2))
        self.hp -= actual_damage
        return actual_damage

def battle():
    player = Character("Hero", hp=100, attack=20, defense=10)
    enemy = Character("Slime", hp=50, attack=15, defense=5)

    print(f"--- A wild {enemy.name} appeared! ---")

    while player.is_alive() and enemy.is_alive():
        # --- PLAYER TURN ---
        print(f"\n{player.name}: {player.hp}/{player.max_hp} HP")
        print(f"{enemy.name}: {enemy.hp}/{enemy.max_hp} HP")
        print("1. Attack  2. Heal")
        
        choice = input("Choose an action: ")

        if choice == "1":
            dmg = enemy.take_damage(player.attack)
            print(f"You slash the {enemy.name} for {dmg} damage!")
        elif choice == "2":
            heal = 20
            player.hp = min(player.max_hp, player.hp + heal)
            print(f"You cast Heal and recovered {heal} HP!")
        else:
            print("You stumbled and wasted your turn!")

        if not enemy.is_alive():
            print(f"\nVictory! The {enemy.name} was defeated.")
            break

        time.sleep(1) # Dramatic pause

        # --- ENEMY TURN ---
        print(f"\n{enemy.name} attacks!")
        dmg = player.take_damage(enemy.attack)
        print(f"The {enemy.name} deals {dmg} damage to you.")

        if not player.is_alive():
            print("\nGame Over... The hero has fallen.")
            break
        
        time.sleep(1)

if __name__ == "__main__":
    battle()