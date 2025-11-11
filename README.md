#  Gestion d'une Bibliothèque Numérique

Ce projet est un TP de programmation orientée objet que nous avions appris au cours durant 1 semaine visant à modéliser et gérer une bibliothèque numérique tout en respectant les principes SRP, PEP8 et les bonnes pratiques de refactoring

#  Objectifs

- Lire et nettoyer un fichier CSV contenant des livres
- Organiser les livres par catégories
- Gérer les emprunts et les retours
- Afficher les livres disponibles et empruntés
- Gérer les erreurs via des exceptions

#  Structure du projet

-`Book` : représente un livre
-`Category` : regroupe des livres par catégorie
 `Library` : regroupe toutes les catégories et gère les emprunts

# Diagramme UML

Voici un diagramme de classe simplifié :
class Book {
  - title: str
  - author: str
  - year: int
  - available: bool
  + borrow(): void
  + return_book(): void
}

class Category {
  - name: str
  - books: List<Book>
  + add_book(book: Book): void
  + get_book(title: str): Book
  + total_available(): int
}

class Library {
  - categories: Dictionnaire[str, Category]
  + borrow_book(category_name: str, title: str): void
  + return_book(category_name: str, title: str): void
  + total_available(): int
}


# Binôme
Ce travail à été réalisé par EDDY 