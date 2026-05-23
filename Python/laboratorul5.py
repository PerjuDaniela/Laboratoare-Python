import sqlite3


# Numele bazei de date
DATABASE_NAME = "library.db"


# Crearea bazei de date și a tabelei
def create_library_database():
    """
    Creează baza de date și tabela books.
    """

    try:
        with sqlite3.connect(DATABASE_NAME) as connection:

            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    year INTEGER,
                    isbn TEXT UNIQUE,
                    available INTEGER DEFAULT 1
                )
            """)

            connection.commit()

            print("Baza de date și tabela au fost create cu succes.")

    except sqlite3.Error as error:
        print("Eroare la crearea bazei de date:", error)


# Adăugarea unei singure cărți
def add_book(title, author, year, isbn):
    """
    Adaugă o carte nouă în baza de date.
    """

    try:
        with sqlite3.connect(DATABASE_NAME) as connection:

            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO books (title, author, year, isbn)
                VALUES (?, ?, ?, ?)
            """, (title, author, year, isbn))

            connection.commit()

            print("Cartea a fost adăugată cu succes.")

    except sqlite3.IntegrityError:
        print("Eroare: ISBN-ul există deja.")

    except sqlite3.Error as error:
        print("Eroare la adăugarea cărții:", error)


# Adăugarea mai multor cărți
def add_multiple_books(books):
    """
    Adaugă mai multe cărți simultan.
    """

    try:
        with sqlite3.connect(DATABASE_NAME) as connection:

            cursor = connection.cursor()

            cursor.executemany("""
                INSERT INTO books (title, author, year, isbn)
                VALUES (?, ?, ?, ?)
            """, books)

            connection.commit()

            print("Cărțile au fost adăugate cu succes.")

    except sqlite3.IntegrityError:
        print("Eroare: Există ISBN-uri duplicate.")

    except sqlite3.Error as error:
        print("Eroare:", error)


# Afișarea tuturor cărților
def show_all_books():
    """
    Afișează toate cărțile din bibliotecă.
    """

    try:
        with sqlite3.connect(DATABASE_NAME) as connection:

            cursor = connection.cursor()

            cursor.execute("SELECT * FROM books")

            books = cursor.fetchall()

            if not books:
                print("Nu există cărți în bibliotecă.")
                return

            for book in books:

                availability = "Da" if book[5] == 1 else "Nu"

                print(
                    f"ID: {book[0]} | "
                    f"Titlu: {book[1]} | "
                    f"Autor: {book[2]} | "
                    f"An: {book[3]} | "
                    f"Disponibilă: {availability}"
                )

    except sqlite3.Error as error:
        print("Eroare:", error)


# Căutarea cărților după autor
def find_books_by_author(author_name):
    """
    Găsește cărțile unui anumit autor.
    """

    try:
        with sqlite3.connect(DATABASE_NAME) as connection:

            cursor = connection.cursor()

            cursor.execute("""
                SELECT * FROM books
                WHERE author LIKE ?
            """, ('%' + author_name + '%',))

            books = cursor.fetchall()

            if books:
                for book in books:
                    print(book)
            else:
                print("Nu au fost găsite cărți.")

    except sqlite3.Error as error:
        print("Eroare:", error)


# Căutarea cărților după interval de ani
def find_books_by_year_range(start_year, end_year):
    """
    Găsește cărțile publicate într-un interval de ani.
    """

    try:
        with sqlite3.connect(DATABASE_NAME) as connection:

            cursor = connection.cursor()

            cursor.execute("""
                SELECT * FROM books
                WHERE year BETWEEN ? AND ?
            """, (start_year, end_year))

            books = cursor.fetchall()

            if books:
                for book in books:
                    print(book)
            else:
                print("Nu au fost găsite cărți.")

    except sqlite3.Error as error:
        print("Eroare:", error)


# Împrumutarea unei cărți
def borrow_book(book_id):
    """
    Marchează cartea ca împrumutată.
    """

    try:
        with sqlite3.connect(DATABASE_NAME) as connection:

            cursor = connection.cursor()

            cursor.execute("""
                SELECT available FROM books
                WHERE id = ?
            """, (book_id,))

            book = cursor.fetchone()

            if book is None:
                print("Cartea nu există.")
                return

            if book[0] == 0:
                print("Cartea este deja împrumutată.")
                return

            cursor.execute("""
                UPDATE books
                SET available = 0
                WHERE id = ?
            """, (book_id,))

            connection.commit()

            print("Cartea a fost împrumutată.")

    except sqlite3.Error as error:
        print("Eroare:", error)


# Returnarea unei cărți
def return_book(book_id):
    """
    Marchează cartea ca returnată.
    """

    try:
        with sqlite3.connect(DATABASE_NAME) as connection:

            cursor = connection.cursor()

            cursor.execute("""
                SELECT * FROM books
                WHERE id = ?
            """, (book_id,))

            book = cursor.fetchone()

            if book is None:
                print("Cartea nu există.")
                return

            cursor.execute("""
                UPDATE books
                SET available = 1
                WHERE id = ?
            """, (book_id,))

            connection.commit()

            print("Cartea a fost returnată.")

    except sqlite3.Error as error:
        print("Eroare:", error)


# Ștergerea unei cărți
def delete_book(book_id):
    """
    Șterge o carte din baza de date.
    """

    try:
        with sqlite3.connect(DATABASE_NAME) as connection:

            cursor = connection.cursor()

            cursor.execute("""
                SELECT * FROM books
                WHERE id = ?
            """, (book_id,))

            book = cursor.fetchone()

            if book is None:
                print("Cartea nu există.")
                return

            cursor.execute("""
                DELETE FROM books
                WHERE id = ?
            """, (book_id,))

            connection.commit()

            print("Cartea a fost ștearsă.")

    except sqlite3.Error as error:
        print("Eroare:", error)


# Afișarea statisticilor
def get_statistics():
    """
    Afișează statisticile bibliotecii.
    """

    try:
        with sqlite3.connect(DATABASE_NAME) as connection:

            cursor = connection.cursor()

            # Numărul total de cărți
            cursor.execute("SELECT COUNT(*) FROM books")
            total_books = cursor.fetchone()[0]

            # Numărul cărților disponibile
            cursor.execute("""
                SELECT COUNT(*) FROM books
                WHERE available = 1
            """)
            available_books = cursor.fetchone()[0]

            # Numărul cărților împrumutate
            cursor.execute("""
                SELECT COUNT(*) FROM books
                WHERE available = 0
            """)
            borrowed_books = cursor.fetchone()[0]

            # Cel mai vechi și cel mai nou an
            cursor.execute("""
                SELECT MIN(year), MAX(year)
                FROM books
            """)

            years = cursor.fetchone()

            print("\n=== Statistici ===")
            print("Număr total de cărți:", total_books)
            print("Cărți disponibile:", available_books)
            print("Cărți împrumutate:", borrowed_books)
            print("Cel mai vechi an:", years[0])
            print("Cel mai recent an:", years[1])

    except sqlite3.Error as error:
        print("Eroare:", error)


# Program principal
def main():

    # Crearea bazei de date
    create_library_database()

    # Date pentru cărți
    books_data = [
        ("Război și pace", "L.N. Tolstoi", 1869, "978-5-17-082549-6"),
        ("Crimă și pedeapsă", "F.M. Dostoievski", 1866, "978-5-17-082550-2"),
        ("Micul Prinț", "Antoine de Saint-Exupery", 1943, "978-5-17-082551-9"),
        ("1984", "George Orwell", 1949, "978-5-17-082552-6"),
        ("Hamlet", "William Shakespeare", 1603, "978-5-17-082553-3"),
        ("Divina Comedie", "Dante Alighieri", 1320, "978-5-17-082554-0"),
        ("Don Quijote", "Miguel de Cervantes", 1605, "978-5-17-082555-7")
    ]

    # Adăugarea cărților
    add_multiple_books(books_data)

    while True:

        print("\n=== Sistem de evidență a bibliotecii ===")
        print("1. Afișează toate cărțile")
        print("2. Adaugă carte")
        print("3. Găsește cărți după autor")
        print("4. Găsește cărți după ani")
        print("5. Împrumută cartea")
        print("6. Returnează cartea")
        print("7. Șterge cartea")
        print("8. Afișează statistici")
        print("0. Ieșire")

        choice = input("Alege o opțiune: ")

        if choice == "1":
            show_all_books()

        elif choice == "2":

            title = input("Titlu: ")
            author = input("Autor: ")
            year = int(input("An: "))
            isbn = input("ISBN: ")

            add_book(title, author, year, isbn)

        elif choice == "3":

            author = input("Introdu autorul: ")

            find_books_by_author(author)

        elif choice == "4":

            start_year = int(input("An început: "))
            end_year = int(input("An sfârșit: "))

            find_books_by_year_range(start_year, end_year)

        elif choice == "5":

            book_id = int(input("Introdu ID-ul cărții: "))

            borrow_book(book_id)

        elif choice == "6":

            book_id = int(input("Introdu ID-ul cărții: "))

            return_book(book_id)

        elif choice == "7":

            book_id = int(input("Introdu ID-ul cărții: "))

            delete_book(book_id)

        elif choice == "8":

            get_statistics()

        elif choice == "0":

            print("Program închis.")
            break

        else:
            print("Opțiune invalidă.")


# Pornirea programului
main()