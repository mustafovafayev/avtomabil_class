class Avtomobil:

    def __init__(self, marka, model, yil, rang, narx):
        self.marka = marka
        self.model = model
        self.yil = yil
        self.rang = rang
        self.narx = narx
        self.tezlik = 0  # boshida avtomobil to'xtab turadi

    def malumot(self):
        print(f"{self.marka} {self.model}, {self.yil}-yil, "
              f"rangi: {self.rang}, narxi: {self.narx}$")

    def tezlash(self, qiymat):
        self.tezlik += qiymat
        print(f"{self.model} tezlashdi. Tezligi: {self.tezlik} km/soat")

    def tormoz(self, qiymat):
        self.tezlik = max(0, self.tezlik - qiymat)  # tezlik manfiy bo'lmaydi
        print(f"{self.model} sekinlashdi. Tezligi: {self.tezlik} km/soat")


avto1 = Avtomobil("Chevrolet", "Cobalt", 2023, "oq", 13000)
avto2 = Avtomobil("Kia", "K5", 2024, "qora", 32000)
avto3 = Avtomobil("BYD", "Song Plus", 2025, "kulrang", 30000)

avto1.tezlash(60)
avto1.tezlash(20)
avto1.tormoz(50)

avto2.rang = "qizil"
avto2.malumot()
