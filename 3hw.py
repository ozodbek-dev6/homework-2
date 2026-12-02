#n dan kichik nechta tub son borligini hisoblang.

n = int(input("n sonini kiriting: "))

soni = 0

for i in range(2, n):
    tub = True

    for j in range(2, i):
        if i % j == 0:
            tub = False
            break

    if tub:
        soni += 1

print(soni)