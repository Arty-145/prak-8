n = int(input("Введите  натуральное число n (n ≥ 2) "))
first = int(input("Введите   число "))
second = int(input("Введите   число  "))

if second > first:
    first, second = second, first

for _ in range(n - 2):
    num = int(input("Введите   число "))
    if num > first:
        second = first
        first = num
    elif num > second:
        second = num

print(f"Наибольшие число, {first}!")
print(f"Второе наибольшие число, {second}!")