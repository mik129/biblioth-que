import csv

class Book:
    def __init__(self, title, author, year, available=True):
        self.title = title
        self.author = author
        self.year = int(year)  
        self.available = available

    def borrow(self):
        if not self.available:
            raise Exception(f"Le livre '{self.title}' n'est pas disponible")
        self.available = False

    def return_book(self):
        self.available = True


class Category:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def get_book(self, title):
        for book in self.books:
            if book.title == title:
                return book
        raise Exception(f"Livre '{title}' introuvable dans la catégorie '{self.name}'.")

    def total_available(self):
        return sum(1 for book in self.books if book.available)


class Library:
    def __init__(self, categories):
        self.categories = categories  

    def borrow_book(self, category_name, title):
        if category_name not in self.categories:
            raise Exception(f"Catégorie '{category_name}' introuvable.")
        book = self.categories[category_name].get_book(title)
        book.borrow()

    def return_book(self, category_name, title):
        if category_name not in self.categories:
            raise Exception(f"Catégorie '{category_name}' introuvable.")
        book = self.categories[category_name].get_book(title)
        book.return_book()

    def total_available(self):
        return sum(cat.total_available() for cat in self.categories.values())


def load_books(filepath):
    categories = {}
    seen = set()

    with open(filepath, newline='', encoding='utf-8') as f:
        reader = csv.reader(f, delimiter=';')
        for row in reader:
            if len(row) != 5 or not row or row[4].strip().lower() != "yes":
                continue
            key = tuple(row[:4])
            if key in seen:
                continue
            seen.add(key)

            category_name, title, author, year, _ = row
            book = Book(title, author, year)
            if category_name not in categories:
                categories[category_name] = Category(category_name)
            categories[category_name].add_book(book)

    return categories


def main():
    try:
        categories = load_books("book.csv")
        library = Library(categories)

        print("Total de livres disponibles :", library.total_available())

        library.borrow_book("Roman", "Le Rouge et le Noir")
        print("Livre emprunté.")

        try:
            library.borrow_book("Roman", "Le Rouge et le Noir")
        except Exception as e:
            print("Erreur :", e)

        library.return_book("Roman", "Le Rouge et le Noir")
        print("Livre rendu.")

        print("Total de livres disponibles :", library.total_available())

    except Exception as e:
        print("Erreur générale :", e)


if __name__ == "__main__":
    main()