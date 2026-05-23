# Laboratorul Nr. 1 - Tipuri de date
# 1. Salutarea utilizatorului


user_name = input("Enter your name: ")
print(f"Hi, {user_name}! Welcome!")

print("\n============================\n")

# 2. Crearea variabilelor


user_name = "Daniela"
device_name = "iPhone"
device_age = 2
is_under_warranty = True

print("Nume utilizator:", user_name)
print("Nume dispozitiv:", device_name)
print("Vechime dispozitiv:", device_age)
print("În garanție:", is_under_warranty)

print("\n============================\n")


# 3. Afișarea tipurilor de date


print("Tip user_name:", type(user_name))
print("Tip device_name:", type(device_name))
print("Tip device_age:", type(device_age))
print("Tip is_under_warranty:", type(is_under_warranty))

print("\n============================\n")


# 4. Lucrul cu șiruri

lower_name = user_name.lower()

result_string = f"{user_name}__{device_name}"

print("Nume cu litere mici:", lower_name)
print("Șir rezultat:", result_string)
print("Lungimea șirului:", len(result_string))

print("\n============================\n")


# 5. Formatarea șirurilor


print(
    f"{user_name} a achiziționat recent "
    f"{device_name}, care are doar "
    f"{device_age} ani."
)

print("\n============================\n")


# 6. Verificare palindrom


is_palindrome = device_name == device_name[::-1]

print("Este palindrom?", is_palindrome)

print("\n============================\n")


# 7. Eliminarea spațiilor inutile

our_text = "We     are located  on Pushkin      Street.   "

result = " ".join(our_text.split())

print("Text original:")
print(our_text)

print("Text corectat:")
print(result)

print("\n============================\n")


# 8. Ascunderea numerelor cardului


card = '5468350018455833'

result = '*' * (len(card) - 4) + card[-4:]

print("Card criptat:", result)

print("\n============================\n")


# 9. Lucrul cu liste

my_list = [1, 9, 0, 9, 10]

if 10 in my_list:
    ten_index = my_list.index(10)
else:
    ten_index = 0

nine_count = my_list.count(9)

print("Lista:", my_list)
print("Indexul lui 10:", ten_index)
print("Numărul de apariții ale lui 9:", nine_count)

print("\n============================\n")


# 10. Operații cu liste


names = ['Peter', 'Maria', 'Alexander', 'Olga']
dates = [1, 3, 5, 7, 9, 10, 12, 14, 16, 18]
items = ['Lamp', 'Table', 'Book', 'Pen', 'Notebook']

# Adăugare nume
names.append("Ann")
names.append("Bob")

# Ștergere elemente
del dates[1]
del dates[5]
del dates[-1]

# Sortare alfabetică
items.sort()

print("Names:", names)
print("Dates:", dates)
print("Items:", items)

print("\n============================\n")


# 11. Produse disponibile


catalog = {"Laptop", "Smartphone", "Headphones", "Camera", "Tablet"}
out_of_stock = {"Camera", "Tablet"}

available_items = catalog - out_of_stock

print("Produse disponibile:", available_items)

print("\n============================\n")


# 12. Ștergere element din set


my_set = {0, 10, 100}
to_delete = 0

my_set.discard(to_delete)

print("Set după ștergere:", my_set)

print("\n============================\n")


# 13. Lucrul cu corteje


product_info = (
    "John Doe",
    "Electronics Store",
    "Laptop",
    "15-inch",
    "Intel i7",
    "16GB RAM"
)

# Verificare
has_laptop = "Laptop" in product_info

# Împărțire
seller_info = product_info[:2]
product_details = product_info[2:]

print("Conține Laptop?", has_laptop)
print("Informații vânzător:", seller_info)
print("Detalii produs:", product_details)

print("\n============================\n")


# 14. Dicționar summary


customer = {
    "owner_name": "Maria",
    "expenses": [120, 200, 150, 300, 250]
}

summary = {
    "owner_name": customer["owner_name"],
    "max_expense": max(customer["expenses"])
}

print("Summary:", summary)

print("\n============================\n")