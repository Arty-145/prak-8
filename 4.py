m = int(input("стартовое количество организмов"))
p = int(input("среднесуточное увеличение в процентах"))
n = int(input("количество дней для размножения"))

for day in range(1, n + 1):
    print(day ,m)
    m += m * p / 100
    m = int(m)