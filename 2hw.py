#Satr beriladi. Undagi unli harflar sonini toping.


s = input("matn kiriting: ")

unlilar = "aeiou"
soni = 0

for i in s.lower():
    if i in unlilar:
        soni += 1

print(soni)