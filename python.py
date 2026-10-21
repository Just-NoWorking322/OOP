# ООП обьектно ориентированное проагаммирование ! 

# human = ['alisher', 20, 'Osh']

## Класс это чертеж чего либо, чертеж это макет тоесть его нельзя напрямую использовать 
## Обьект (Экземпляр) - это полноценная сделанная по чертежу вещь



class Cat:
    def __init__(self, name: str, color: str):
        self.name = name 
        self.color = color 

    def say_meow(self):
        print(f'{self.name} МЯУ-МЯУ')

cat1 = Cat(name="Барсик", color='Рыжий')
print(cat1.name, cat1.color)
cat1.say_meow()

cat2 = Cat(name="Черныш", color="Белый")
print(cat2.name, cat2.color)
cat2.say_meow()

class PiggyBank:
    def __init__(self, owner):
        self.owner = owner 
        self.coins = 0
        
    def add_money(self, amount: int):
        if amount > 0:
            self.coins += amount
            print(f"В копилке {self.owner}, добавлено {amount} монет, Всего {self.coins} долларов")
        else:
            print(f'Введите правильную сумму монет в числах(1, 2, 3, 4, 5) ')

    def break_piggy(self) -> int:
        saved = self.coins
        self.coins = 0 
        print(f"Вы разбили копилку {self.owner}, В ней {saved} монет")
        return saved

mr_piggy = PiggyBank("МУРЗИК")
mr_piggy.add_money(100)
mr_piggy.add_money(500)
mr_piggy.add_money(10000) 

cash = mr_piggy.break_piggy()
print(f"У нас на руках теперь: {cash} сом.")
print(f"Остаток в копилке: {mr_piggy.coins} сом.")
