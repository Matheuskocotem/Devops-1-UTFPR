from flask_appbuilder import Model
from sqlalchemy import Column, Integer, String, Text, Date, Float, Boolean
from sqlalchemy.orm import validates
from datetime import date


class Book(Model):
    """
    Modelo de Livro para o sistema LibraryTech Solutions
    Campos: ISBN, Título, Autor, Editora, Data Publicação, Preço, Disponível
    """
    id = Column(Integer, primary_key=True)
    isbn = Column(String(13), unique=True, nullable=False)
    title = Column(String(200), nullable=False)
    author = Column(String(150), nullable=False)
    publisher = Column(String(100))
    publication_date = Column(Date)
    price = Column(Float, default=0.0)
    available = Column(Boolean, default=True)
    description = Column(Text)
    
    @validates('isbn')
    def validate_isbn(self, key, isbn):
        """Valida formato ISBN-10 ou ISBN-13"""
        isbn_clean = isbn.replace('-', '').replace(' ', '')
        if len(isbn_clean) not in [10, 13]:
            raise ValueError("ISBN deve ter 10 ou 13 dígitos")
        if not isbn_clean.isdigit():
            raise ValueError("ISBN deve conter apenas números")
        return isbn
    
    @validates('price')
    def validate_price(self, key, price):
        """Valida que o preço não seja negativo"""
        if price < 0:
            raise ValueError("Preço não pode ser negativo")
        return price
    
    def __repr__(self):
        return f"<Book {self.title} by {self.author}>"
