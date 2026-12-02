#n beriladi. Quyidagicha amal qilamiz va
#0ga yetguncha necha qadam ketishini sanaymiz:

n = int(input("sonii kiriting: "))

qadam = 0

while n > 0:
    if n % 2 == 0:
        n = n // 2
    else:
        n = n - 1

    qadam += 1

print(qadam)

