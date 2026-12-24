from abc import ABC, abstractmethod

class Character(ABC):
    def __init__(self, name, health, damage):
        self.name = name
        self.health = health
        self.damage = damage

    def attack(self, target: 'Character'):
        print(f"{self.name} attacked {target.name}")
        target.health -= self.damage
        print(f"{target.name}'s health now is {target.health}")

    @abstractmethod
    def row_power(self, target: 'Character'):
        pass

    def __str__(self):
        return f"[{self.__class__.__name__}: {self.name} | Health: {self.health} | Damage Power: {self.damage}]"

class Player(Character):
    def __init__(self, name, health, damage):
        super().__init__(name, health, damage)
        self.backpack = []

    def row_power(self, target):
        print(f"{self.name} used [ROW POWER], successfully dodged {target.name}")

    def take(self, item: 'Item'):
        self.backpack.append(item)
        return f"{self.name} took {item}"

    def show_backpack(self):
        print(f"---{self.name}'s Inventory---")
        if not self.backpack:
            print(f"{self.name}'s BackPack is empty")
        else:
            for item in self.backpack:
                print(f"{self.name} took {item}")

class Enemy(Character):
    def __init__(self, name, health, damage, extra_damage):
        super().__init__(name, health, damage)
        self.extra_damage = extra_damage

    def row_power(self, target):
        self.damage += 12
        target.health -= self.damage
        print(f"{self.name} attacked {target.name} with [ROW POWER]")
        print(f"{target.name}'s health now is {target.health}")


class Item:
    def __init__(self, name, special):
        self.name = name
        self.special = special

    def __str__(self):
        return f"[{self.name}] is used to {self.special}"

class Potion(Item):
    def __init__(self, name, special, heal):
        super().__init__(name, special)
        self.heal = heal

    def drink(self, target: Character):
        target.health += self.heal
        print(f"{target.name} used potion")
        print(f"{target.name}'s health now is {target.health}")


class Sword(Item):
    def __init__(self, name, special, damage):
        super().__init__(name, special)
        self.damage = damage
        

flask = Potion("Flask", "Healing", 40)

sword = Sword("Sword", "attacking", 80)

Lola = Player("Lola", 100, 23)

wizer = Enemy("Wizer", 140, 30, 140)


Lola.take(flask)

Lola.take(sword)

Lola.show_backpack()

wizer.attack(Lola)

flask.drink(Lola)

Lola.attack(wizer)

Lola.attack(wizer)

Lola.row_power(wizer)
wizer.row_power(Lola)

print(Lola)
print(wizer)
print(flask)