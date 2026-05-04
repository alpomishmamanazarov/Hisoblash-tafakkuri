from abc import ABC, abstractmethod

class Nashr(ABC):
    def __init__(self, nom, muallif):
        self.nom = nom
        self.muallif = muallif

    @abstractmethod
    def malumot(self):
        pass

class Kitob(Nashr):
    def __init__(self, nom, muallif, betlar_soni):
        super().__init__(nom, muallif)
        self.__betlar_soni = betlar_soni

    @property
    def betlar_soni(self):
        return self.__betlar_soni

    @betlar_soni.setter
    def betlar_soni(self, qiymat):
        if qiymat > 0:
            self.__betlar_soni = qiymat
        else:
            print("Xato: Betlar soni manfiy bo'lmaydi!")

    def malumot(self):
        return f"Kitob: {self.nom}, Muallif: {self.muallif}, {self.__betlar_soni} bet."

class Jurnal(Nashr):
    def __init__(self, nom, muallif, soni):
        super().__init__(nom, muallif)
        self.soni = soni

    def malumot(self):
        return f"Jurnal: {self.nom}, Nashr soni: №{self.soni}, Muallif: {self.muallif}."

def nashrlarni_chiqar(royxat):
    for n in royxat:
        print(n.malumot())

kitob1 = Kitob("O'tkan Kunlar", "Abdulla Qodiriy", 400)
jurnal1 = Jurnal("Ma'rifat", "Tahririyat", 12)

katalog = [kitob1, jurnal1]

print("--- Kutubxona Katalogi ---")
nashrlarni_chiqar(katalog)

print("\n--- Inkapsulyatsiya Tekshiruvi ---")
print(f"Asl betlar soni: {kitob1.betlar_soni}")
kitob1.betlar_soni = 450
print(f"O'zgartirilgan betlar: {kitob1.betlar_soni}")