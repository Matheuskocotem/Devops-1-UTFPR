"""
Testes unitários para o modelo Book do LibraryTech
"""
import pytest
from datetime import date
from app.models import Book


def test_book_creation():
    """Testa criação de um livro"""
    book = Book(
        isbn='9788535902778',
        title='Clean Code',
        author='Robert C. Martin',
        publisher='Prentice Hall',
        publication_date=date(2008, 8, 1),
        price=89.90,
        available=True,
        description='A Handbook of Agile Software Craftsmanship'
    )
    
    assert book.isbn == '9788535902778'
    assert book.title == 'Clean Code'
    assert book.author == 'Robert C. Martin'
    assert book.price == 89.90
    assert book.available is True


def test_isbn_validation_length():
    """Testa validação de comprimento do ISBN"""
    book = Book()
    
    # ISBN válido com 13 dígitos
    valid_isbn = book.validate_isbn('isbn', '9788535902778')
    assert valid_isbn == '9788535902778'
    
    # ISBN válido com 10 dígitos
    valid_isbn_10 = book.validate_isbn('isbn', '0132350882')
    assert valid_isbn_10 == '0132350882'
    
    # ISBN inválido (muito curto)
    with pytest.raises(ValueError, match="ISBN deve ter 10 ou 13 dígitos"):
        book.validate_isbn('isbn', '123')
    
    # ISBN inválido (muito longo)
    with pytest.raises(ValueError, match="ISBN deve ter 10 ou 13 dígitos"):
        book.validate_isbn('isbn', '12345678901234')


def test_isbn_validation_numeric():
    """Testa validação de caracteres numéricos do ISBN"""
    book = Book()
    
    # ISBN com letras
    with pytest.raises(ValueError, match="ISBN deve conter apenas números"):
        book.validate_isbn('isbn', 'ABC1234567')


def test_price_validation():
    """Testa validação de preço"""
    book = Book()
    
    # Preço válido
    valid_price = book.validate_price('price', 49.90)
    assert valid_price == 49.90
    
    # Preço zero (válido)
    valid_zero = book.validate_price('price', 0.0)
    assert valid_zero == 0.0
    
    # Preço negativo (inválido)
    with pytest.raises(ValueError, match="Preço não pode ser negativo"):
        book.validate_price('price', -10.0)


def test_book_repr():
    """Testa representação string do livro"""
    book = Book(
        title='Python Fluente',
        author='Luciano Ramalho'
    )
    
    assert repr(book) == "<Book Python Fluente by Luciano Ramalho>"
