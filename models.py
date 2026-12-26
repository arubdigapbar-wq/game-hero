class Hero:
    def __init__(self, name, hp, power):
        self._name = name
        self._hp = hp
        self._power = power

    def __str__(self):
        return f"Hero: {self._name}, HP: {self._hp}, Power: {self._power}"