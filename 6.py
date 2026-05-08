import random

secret_number = random.randint(1, 10)

for i in range(1, 4):
    guess = int(input(f"Попытка {i}: "))
    if guess == secret_number:
        print("Угадали!")
        break
    else:
        if guess < secret_number:
            print("Неверно, попробуйте больше")
        else:
            print("Неверно, попробуйте меньше")
else:
    print(f"Попытки закончились. Загаданное число было {secret_number}.")