import random
# login = input("Enter your login:")
# password = int(input("Enter your password:"))

# if login == "login" and password == 1234:
#     print("Tizimga muvafaqqiyatli kirildi!")
# else:
#     print("Login yoki Parolda xatolik!")
# def salomBer(ism):
#     return f"Salom {ism}"
# print(salomBer("Dunyo"))
# ======================================1=========================================
# def juftyokitoq():
#     a = int(input("Son kiriting: "))
#     if a % 2 == 0:
#         print("Juft son")
#     else:
#         print("Toq son")
# juftyokitoq()
# =======================================2========================================

# def sonKubi():
#     a = int(input("Son kiriting: "))
#     print(a ** 3)
# sonKubi()
# ========================================3=========================================
# def sonmanfiymusbiy():
#     a = int(input("Son kiriting: "))
#     if a > 0:
#         print("Son +")
#     else:
#         print("Son -")
# sonmanfiymusbiy()
# ========================================4=======================================
# def sonsolishtirish():
#     a = int(input("Son kiriting: "))
#     b = int(input("Son kiriting: "))
#     if a > b:
#         print("a son b sondan katta")
#     else:
#         print("b son a sondan katta")
# sonsolishtirish()
# =========================================5=======================================
# def matnqoshish():
#     a = input("Matn Kiriting: ")
#     b = input("Matn Kiriting: ")
#     print(f"Siz kiritgan ikkita matn: {a + b}")
# matnqoshish()
# ===========================================6====================================
# def ortahissob():
#     a = int(input("Son kiriting: "))
#     b = int(input("Son kiriting: "))
#     print((a + b) / 2)
# ortahissob()
# ===========================================9=====================================
# def tortmartakopaytirish():
#     a = int(input("Son kiriting: "))
#     b = int(input("Son kiriting: "))
#     c = int(input("Son kiriting: "))
#     d = int(input("Son kiriting: "))
#     print(a*b*c*d)
# tortmartakopaytirish()
# ==========================================10======================================
# def matnuzunligi():
#     a = input("Matn kiriting: ")
#     print(len(a))
# matnuzunligi()
# ============================================11========================================
# soz = input("So'z kiriting: ")
#
# if soz == soz[::-1]:
#     print(f"'{soz}' palindrom so'z.")
# else:
#     print(f"'{soz}' palindrom so'z emas.")
# =============================================12======================================
# def unli_undosh_sanash():
#     unli_harf = "aeiouAEIOU"
#     undosh_son = 0
#     unli_son = 0
#
#     matn = input("Matn kiriting: ")
#
#     for belgi in matn:
#         if belgi.isalpha():
#             if belgi in unli_harf:
#                 unli_son += 1
#             else:
#                 undosh_son += 1
#
#     print(f"Unli harflar soni: {unli_son}")
#     print(f"Undosh harflar soni: {undosh_son}")
#
# unli_undosh_sanash()
# =========================================================13=================================

# def ism_sharif_formatlash():
#     ism = input("Ismingizni kiriting: ")
#     sharif = input("Sharifingizni kiriting: ")
#
#     # capitalize() faqat birinchi harfni katta qiladi, qolganlarini kichik
#     ism = ism.capitalize()
#     sharif = sharif.capitalize()
#
#     print(f"Formatlangan ism-sharif: {ism} {sharif}")
#
# ism_sharif_formatlash()
# =================================================14====================================
# mevalar = ["olma", "nok", "uzum"]
# mevalar.append("anor")
# print(mevalar)
# ============================================================================
# mevalar.insert(2, "anor")
# print(mevalar)
# ============================================================================
# mevalar.insert(3, "anor")
# print(mevalar)
# ============================================================================
# mevalar.pop(1,)
# print(mevalar)
# ============================================================================
# raqam = [1,4,5,3,7,2,8,6]
# raqam.sort()
# print(raqam)
# ============================================================================
# matn = "                     Random Text                     "
# print(matn.upper())
# ============================================================================
# print(matn.lower())
# ============================================================================
# print(matn.strip())
# ============================================================================
# print(matn.strip().split(' '))
while True:
    random_son = (random.randint(1, 10))
    user_javob = input("O'yinni boshlaymizmi? [Y/n]")
    if user_javob.lower() != "y":
        break
    else:
        while True:
            user_son = input("Enter a number: ")

            if user_son == user_son:
                if int(user_son) == random_son:
                    print("Siz random sonni topdingiz! Istasangiz yana o'ynashimiz mumkin:")
                    break
                elif int(user_son) < random_son:
                    print("Siz random sonni topaolmadingiz! Yana bir bora urinib ko'ring:")
                    print("Siz yozgan son random sondan kichkina!")
                elif int(user_son) > 10:
                    print("10 katta son kiritmang bu xato! Random son faqat 10 gacha bo'ladi!")
                elif int(user_son) > random_son:
                    print("Siz random sonni topaolmadingiz! Yana bir bora urinib ko'ring:")
                    print("Siz yozgan son random sondan katta!")


