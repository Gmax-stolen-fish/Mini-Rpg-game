class Inventory:
    def __init__(self, rarity, item, damage):
        self.rarity = rarity
        self.item = item
        self.damage = damage

    def __str__(self):
        return f"[{self.rarity}] {self.item}: {self.damage} DG"


inventory = [
    Inventory("RARE", "dragon sword", 370),
    Inventory("COMMON", "stick", 14),
    Inventory("Mid", "sword", 160)
]

print('---Inventory---')

for item in inventory:
    print(item)
