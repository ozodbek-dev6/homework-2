#`n` **ta** boshlang‘ich Fibonacci sonlari ichidan **faqat juft**larini yig‘indisini toping.

#Eslatma: Bu yerda n — nechta hadi (1-had 0, 2-had 1), siz istasangiz variantni
#  “≤N bo‘lganlari yig‘indisi”ga ham moslab beraman.

n = int(input("n: "))

a = 0
b = 1
i = 0
yigindi = 0

while i < n:
    if a % 2 == 0:
        yigindi += a

    a, b = b, a + b
    i += 1

print(yigindi)