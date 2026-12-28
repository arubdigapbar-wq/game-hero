from models import Hero

# 1-тест: Қалыпты жағдай
hero1 = Hero("Aru", 100, 20)
hero1.take_damage(30)

assert hero1._hp == 70

# 2-тест: Шеткі жағдай
hero2 = Hero("Aru", 100, 20)
hero2.take_damage(150)

assert hero2._hp == 0

print("Барлық тест сәтті өтті!")