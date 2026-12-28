class Hero:
    def __init__(self, name, hp, power):
        self._name = name
        self._hp = hp
        self._power = power

    def take_damage(self, damage):
        self._hp = max(0, self._hp - damage)

    def attack(self, enemy):
        enemy.take_damage(self._power)

    def __str__(self):
        return f"{self._name}: HP={self._hp}, Power={self._power}"