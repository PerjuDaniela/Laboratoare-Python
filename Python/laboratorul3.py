import re

# 1. Verificarea codului de produs
def check_product_code(code):

    # Expresia regulată verifică:
    # ^          -> începutul textului
    # [A-Z]      -> o literă mare
    # \d{3}      -> exact 3 cifre
    # $          -> sfârșitul textului
    pattern = r'^[A-Z]\d{3}$'

    # Returnează True dacă formatul este corect
    return bool(re.match(pattern, code))


product_code = "B152"

result = check_product_code(product_code)

print(result)


# 2. Extragerea informațiilor despre cărți
def extract_book_info(data):

    # Separăm textul după virgulă
    items = data.split(",")

    # Liste pentru stocarea datelor
    titles = []
    authors = []
    years = []

    # Parcurgem lista câte 3 elemente:
    # titlu, autor, an
    for i in range(0, len(items), 3):

        # Adăugăm titlul în listă
        titles.append(items[i])

        # Adăugăm autorul în listă
        authors.append(items[i + 1])

        # Adăugăm anul publicării
        years.append(items[i + 2])

    # Returnăm listele
    return titles, authors, years


data = "The Great Gatsby,F. Scott Fitzgerald,1925,1984,George Orwell,1949,To Kill a Mockingbird,Harper Lee,1960"

titles, authors, years = extract_book_info(data)

print("Titluri:", titles)
print("Autori:", authors)
print("Ani:", years)


# 3. Verificarea formatului emailului
def check_email_format(email):

    # Verificăm formatul:
    # nume_utilizator@domeniu.extensie
    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

    # Returnează True dacă emailul este valid
    return bool(re.match(pattern, email))


email = "owner@example.com"

result = check_email_format(email)

print(result)


# 4. Verificarea restricțiilor alimentare
def check_restrictions(data):

    # Căutăm cuvintele:
    # gluten, lactose sau nuts
    pattern = r'\b(gluten|lactose|nuts)\b'

    # IGNORECASE ignoră literele mari și mici
    return bool(re.search(pattern, data, re.IGNORECASE))


client_data = "My diet excludes products containing lactose and gluten."

if check_restrictions(client_data):
    print("Restricții alimentare detectate.")
else:
    print("Nu au fost detectate restricții alimentare.")


# 5. Extragerea numerelor de telefon
def extract_phone_numbers(text):

    # Căutăm numere în formatele:
    # (123) 456-7890
    # 123-456-7890
    # 123.456.7890
    # 123 456 7890
    pattern = r'\(\d{3}\)\s\d{3}-\d{4}|\d{3}-\d{3}-\d{4}|\d{3}\.\d{3}\.\d{4}|\d{3}\s\d{3}\s\d{4}'

    # Returnăm toate numerele găsite
    return re.findall(pattern, text)


text = "Hi, here are some phone numbers: (123) 456-7890, 987-654-3210, 555.555.5555, 111 222 3333."

print(extract_phone_numbers(text))