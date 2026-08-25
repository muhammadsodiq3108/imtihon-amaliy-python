#4  taomlar buyurtmasi va yetkazib berish
class Order:
    def __init__(self):
        self.taomlar=[]
        self.umumiy_summa = 0

    def taom_qoshish(self, nomi ,narxi):
        self.taomlar.append(nomi)
        self.umumiy_summa = self.umumiy_summa + narxi
        print(nomi, "qoshildi, Narxi:", narxi , "so'm")

    def yetkazib_berish_hisobla(self):
        if self.umumiy_summa > 100_000:
            yetkazib_berish = 0
        else:
            yetkazib_berish = 15_000

        jami_tolov = self.umumiy_summa + yetkazib_berish

        print("taomlar summasi:" , self.umumiy_summa, "so'm")
        print("yetkazib berish:" , yetkazib_berish, "so'm")
        print("jami tolov:" , jami_tolov, "so'm")

        return jami_tolov

 
buyurtma = Order()

buyurtma.taom_qoshish("osh", 100_000)
buyurtma.taom_qoshish("hotdog", 15_000)
buyurtma.taom_qoshish("cola", 18_000)

buyurtma.yetkazib_berish_hisobla()




#5 mehmonxona xonalarini band qilish (Hotel reservation)

import datetime


xonalar = {
    "101": [],
    "102": [],
    "103": [],
}


def sana(matn):
    """Matnni ('2026-08-20') haqiqiy sanaga aylantiradi"""
    return datetime.datetime.strptime(matn, "%Y-%m-%d").date()


def bosh_mi(xona, kirish, chiqish):
    """Xona shu sanalarda bo'shmi, tekshiradi"""
    for mavjud_kirish, mavjud_chiqish in xonalar[xona]:
        if (kirish< mavjud_chiqish) and (mavjud_kirish < chiqish):
            return False
    return True


def bron_qil(xona, kirish_matn, chiqish_matn):
    """Xonani bron qilishga harakat qiladi"""
    kirish = sana(kirish_matn)
    chiqish = sana(chiqish_matn)

    if chiqish <= kirish:
        print("xato chiqish saasi kirish sanasidan keyin bolishi kerak")
        return

def bosh_mi(xona, kirish, chiqish):
    for mavjud_kirish, mavjud_chiqish in xonalar[xona]:
        if kirish < mavjud_chiqish and mavjud_kirish < chiqish:
            return False
    return True




def bosh_xonalar(kirish_matn, chiqish_matn):
    """Berilgan sanalarda bo'sh xonalarni ko'rsatadi"""
    kirish = sana(kirish_matn)
    chiqish = sana(chiqish_matn)

    print(f"{kirish.strftime('%d.%m.%Y')} - {chiqish.strftime('%d.%m.%Y')} oraligida bosh xonalar: ")
    for xona in xonalar:
        if bosh_mi(xona, kirish, chiqish):
            print(f" - {xona} - xona bo'sh")



def hammasini_korsat():
    print("--barcha bronlar --")
    for xona, bandlar in xonalar.items():
        if not bandlar:
            print(f"{xona}-xona: bron yo'q")
        for kirish, chiqish in bandlar:
            print(f"{xona}-xona: {kirish.strftime('%d,%m,%Y')} - {chiqish.strftime('%d,%m,%Y')}")


    


bron_qil("101", "2026-08-20", "2026-08-25")
bron_qil("101", "2026-08-23", "2026-08-28")   # bu band chiqishi kerak
bron_qil("101", "2026-08-25", "2026-08-30")   # bu bo'sh chiqishi kerak

bosh_xonalar("2026-08-22", "2026-08-24")
hammasini_korsat()









#10 

def hissobla_maosh(ishlangan_soat, soatlik_xaq):
    standart_soat = 40

    if ishlangan_soat <= standart_soat:
        maosh = ishlangan_soat * soatlik_xaq
        overtime_soat = 0 

    else:
        overtime_soat = ishlangan_soat - standart_soat
        soatni_bilish= standart_soat * soatlik_xaq
        overtime_stavka = soatlik_xaq*1.5
        overtime_qism = overtime_soat * overtime_stavka
        maosh = soatni_bilish + overtime_qism

    print("ishlangan soat:" , ishlangan_soat)
    print("over time :", overtime_soat)
    print("jamio maosh:", maosh, "so'm")

    return maosh

hissobla_maosh(23, 50000)

