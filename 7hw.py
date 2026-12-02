#Butun son `n` beriladi. Agar uning **har bir raqami** son raqamlari 
#soniga teng darajaga ko‘tarilib, **yig‘indisi** `n`ga teng bo‘lsa → `True`, aks holda `False`
n = int(input("soni kiriting: "))

son = n
k = 0

while son > 0:
    k += 1
    son //= 10

son = n
yigindi = 0

while son > 0:
    raqam = son % 10
    yigindi += raqam ** k
    son //= 10

print(yigindi == n)