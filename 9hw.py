#Foydalanuvchidan bitta gap qabul qilinsin. Gap tarkibidagi "yomon" so'zi "yaxshi" 
# so'ziga almashtirilsin va yangi gap bilan birga, gapda nechta "yaxshi" so'zi
#  borligi ham chiqarilsin.

gap = input("sozni kiriting: ")

yangi_gap = gap.replace("yomon", "yaxshi")
soni = yangi_gap.count("yaxshi")

print(yangi_gap)
print(soni)