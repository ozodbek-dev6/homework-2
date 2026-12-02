#Gapni so'zlarga ajratish va birlashtirish
# Foydalanuvchidan bitta gap qabul qilinsin. Gap so'zlarga ajratilib, 
# so'zlar teskari tartibda "-" belgisi bilan birlashtirilib chiqarilsin.


gap = input("gapni kiriting: ")

sozlar = gap.split()
yangi_gap = "-".join(sozlar[::-1])

print(yangi_gap)