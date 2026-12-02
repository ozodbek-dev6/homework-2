#Ikkilik sanoq tizimidagi satr ko‘rinishidagi son (masalan, 1011) beriladi.
#  Uni o‘nlikka o‘tkazing.

b = input("soni kiriting: ")

son = 0

for i in b:
    son = son * 2 + int(i)

print(son)