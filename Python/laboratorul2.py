# Laboratorul nr. 2
# Condiții, cicluri, funcții

# 1. Verificarea dacă terenul este pătrat


length = 121
width = 100

result = length == width

print("1. Teren pătrat:", result)


# 2. Calcularea primei angajatului

salary = 150000
work_experience = 3

if work_experience < 3:
    result = 0
elif 3 <= work_experience <= 6:
    result = salary * 2
elif 7 <= work_experience <= 15:
    result = salary * 5
else:
    result = salary * 10

print("2. Prima angajatului:", result)

# 3. Produse cu preț <= 500


sales = {
    "laptop": 700,
    "smartphone": 100,
    "headphones": 50,
    "mouse": 20,
    "keyboard": 40
}

affordable_products = []

for product, price in sales.items():
    if price <= 500:
        affordable_products.append(product)

print("3. Produse accesibile:", affordable_products)



# 4. Verificarea listelor opuse


lst_1 = ["1", "0", "0", "1"]
lst_2 = ["0", "1", "1", "0"]

result = lst_1 == lst_2[::-1]

print("4. Liste opuse:", result)


# 5. Verificarea diagonalelor matricei


m = [[1, 23, 4],
     [3, 2, 1],
     [1, 3, 4]]

main_diagonal = 0
secondary_diagonal = 0

n = len(m)

for i in range(n):
    main_diagonal += m[i][i]
    secondary_diagonal += m[i][n - i - 1]

result = main_diagonal == secondary_diagonal

print("5. Diagonale egale:", result)


# 6. Sortare și filtrare tuple

input_list = [
    ('Anna', 13),
    ('Ivan', 20),
    ('Irina', 23),
    ('Olga', 25),
    ('Ivan', 30),
    ('Oleg', 24),
    ('Olga', 26)
]

result = list(filter(lambda x: x[1] % 5 == 0, input_list))
result = sorted(result, key=lambda x: x[1], reverse=True)

print("6. Lista filtrată și sortată:", result)



# 7. Ipoteza Collatz


def collatz_conjecture(n):
    result = [n]

    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1

        result.append(n)

    return result


print("7. Collatz pentru 8:", collatz_conjecture(8))
print("7. Collatz pentru 3:", collatz_conjecture(3))