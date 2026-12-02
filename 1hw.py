#Butun son beriladi. Agar sonni teskari yozganda ham 
# o‘zi bilan teng bo‘lsa → True, aks holda False.


n = input("n sonini kiriting: ")

teskari = n[::-1]

if n == teskari:
    print(True)
else:
    print(False)