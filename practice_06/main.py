class Instrument:
    def __init__(self, name):
        self.name = name

    def play(self):
        return "Общее действие"


class Piano(Instrument):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color

    def play(self):
        return "Динь"


class Drum(Instrument):
    def play(self):
        return "Бум"


first = Piano("Пианино 2", "белое")
second = Drum("Барабан 2")

for item in [first, second]:
    print(item.name, item.play())

print(first.color)
