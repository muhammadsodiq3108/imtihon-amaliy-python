#  10- xodimlar maoshi va overtime hisobi   
def hisobla_maosh(ishlangan_soat, soatlik_xaq):
    standart_soat = 40
    
    if ishlangan_soat <= standart_soat:    # bu joyda kiritgandagi ishklagan soati standart soatga yani 40 ga teng yoki undan kichik bolsa 
        maosh = ishlangan_soat * soatlik_xaq                                                      #ishlagan soatiga yarasha xaq chiqaradi
        overtime_soat = 0
        
    else:                                                   #aks holda degani yani standart soatdan koproq ishlagan bolsa 
        overtime_soat = ishlangan_soat - standart_soat        # bu ishlangan soatdan standartni ayrib necha soat ortiqcha ishlaganini aniqlab beradi 
        soatni_bilish= standart_soat * soatlik_xaq   #bu joyda ishlagan soat strandartdan otgan bolsa 
        overtime_stavka = soatlik_xaq * 1.5                       # chiqgan soatlik haqni 1.5 ga kopaytirib overtimega bonus sifatida pul 
        overtime_qism = overtime_soat * overtime_stavka            # keyin tepada aniqlangan overtime soatga yani ortiqcha ishlagan soatiga 1.5 ni kopaytirib berish uchun  yozilgan bu
        maosh = soatni_bilish + overtime_qism                      # ishlagan soatiga va overtimega beriladigan summani jamini hissoblab berish uchun bu 
    
    print("Ishlangan soat:", ishlangan_soat)                        # bu necha soat ishlaganini ciqariw uchun 
    print("Overtime soat:", overtime_soat)                          # ortiqcha ishlagan soatini chiqarish uchun
    print("Jami maosh:", maosh, "so'm")                             # va ohirida yozganim ishlagan soati bilan overtimeni jamini ekranda chiqarib berish uchun 
    
    return maosh                                                 #   natijani har doim qaytarib beradi doim ishlata olishimiz uchuun


hisobla_maosh(1, 60000)                               # bu yerga tepada yozgan kodiimni ishlatish  yani hisobla maosh deb ( 1 - ishlagan soatini   keyin soatiga beriladigan soatlik maoshni yoziladi )


# 4 - taomlar buyurtmasi va yetkazub berish

# Order klassi - taom buyurtmasi va yetkazib berish hisobi
# class Order:                                                          
#     def __init__(self):                                      # 
#         self.taomlar = []                                          #           taomlar - , hozir bo'sh list
#         self.umumiy_summa = 0                                  #    umumiy_summa - hozir 0, taom qo'shilganda summasi quwilib ketaveradi 

#     def taom_qoshish(self, nomi, narxi):                                        # taom_qoshish - bu bilan taom qoshiladi  (nomi va narxi kiritiladi)
#         self.taomlar.append(nomi)                                         #         taomlarga yanni royxatga taom nomini qo'shadi 
#         self.umumiy_summa = self.umumiy_summa + narxi                          #    tepadagi  umumiy_summa ga yangi taomning narxini qoshib  yozib qoyadi
#         print(nomi, "qo'shildi. Narxi:", narxi, "so'm")            #     qoshilgan taom nomini qoshildi deb chiqarib  narxi  deb narxi  shuncha som deb chiqaradi

#     def yetkazib_berish_hisobla(self):                                     #   bu yetkazib berish narxini hisoblaydi
#         if self.umumiy_summa > 100000:                               # agar umumiy_summa 100 mingdan katta bo'lsa degan manoni beradi va  
#             yetkazib_berish = 0                                                                                # yetkazib_berish ni bepul qilib beradi
#         else:                                                           # aks holda, yani 100 mingdan kam bolsa  
#             yetkazib_berish = 15000                                                        # yetkazib_berish ni 15000 som qilib qoyish uchun 

#         jami_tolov = self.umumiy_summa + yetkazib_berish                #   umumiy summa bilan yetkazib berish  narxini qoshadi

#         print("Taomlar summasi:", self.umumiy_summa, "so'm")                 #                    taomlar narxini chiqarish uchun 
#         print("Yetkazib berish:", yetkazib_berish, "so'm")             #   yetkazib berish narxini ekranga  chiqarib berish uchun 
#         print("Jami to'lov:", jami_tolov, "so'm")                      #      taom va yetkazib berish narxini bitta qilib chiqarib beradi

#         return jami_tolov                                              # natijani har doim qaytarib beradi keyin ishlatiwimiz  ucun


# # Sinab ko'rish:
# mening_buyurtmam = Order()                                              # Order qolipidan yangi obyekt, ya'ni aniq bir buyurtma yaratyapman

# mening_buyurtmam.taom_qoshish("Osh", 45000)                             #  bu yerga hohlagan narsani yani taom nomini  va  narxini kiritiw ucun 
# mening_buyurtmam.taom_qoshish("Somsa", 8000)                           #
# mening_buyurtmam.taom_qoshish("fanta", 14000)                             # 

# mening_buyurtmam.yetkazib_berish_hisobla()                              # shu buyurtma uchun yetkazib berish va jami to'lovni hisoblab, ekranga chiqarib beradi





# kvadrat = lambda  x:  x**2
# print(kvadrat (2))


# a = 15
# b = 23 
# taqqosla = lambda a , b : a if a > b else b         #   → "katta" degan o'zgaruvchiga lambda funksiyani yozib qo'yamiz,
# print(taqqosla(a,b))                                                   #u a va b degan ikkita parametrni oladi VA agar a, b dan katta bo'lsa — a ni qaytaradi,
#                                                     #  aks holda (a b dan katta bo'lmasa) — b ni qaytaradi      
                      

# sonlar = [2, 4, 6, 8, 10]

# kopaytir = list(map(lambda x: x*3, sonlar))
# print(kopaytir)


# ismlar = [ "sodiq" , "islom" , "bobur" , "abdulloh" , "ali"]                              
                                                                                        
# names =list(map(lambda ism : ism.upper(), ismlar))                                                                                 
# print(names)                                                                                        
                                                                                        

                                                                                       
                                                                                            

# mahsulotlar = [
# ("Laptop", 800),
# ("Phone", 500),
# ("Mouse", 25),
# ("Keyboard", 70),
# ("Monitor", 300)
# ] 

# osish_tartibi = sorted(mahsulotlar, key=lambda x: x[1])
# print(osish_tartibi)

# kamayishi= sorted(mahsulotlar, key =lambda x :x[1] , reverse=True)
# print(kamayishi)

# saralash = list(filter(lambda x: x[1] > 100 , mahsulotlar))
# print(saralash)
