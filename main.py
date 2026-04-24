class Kitob:
    def __init__(self, nomi, muallif):
        self.nomi = nomi
        self.muallif = muallif

    def info(self):
        print(f"Kitob nomi: {self.nomi}")

class Darslik(Kitob):
    def info(self):
        super().info()
        print("Bu darslik")


k1 = Kitob("O‘tgan kunlar", "Abdulla Qodiriy")
d1 = Darslik("Matematika", "Ali")

k1.info()
d1.info()
