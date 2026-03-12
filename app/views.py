from flask_appbuilder import ModelView
from flask_appbuilder.models.sqla.interface import SQLAInterface
from flask_appbuilder.fieldwidgets import BS3TextFieldWidget
from flask_appbuilder.widgets import ShowWidget
from wtforms.validators import DataRequired, Length
from app import appbuilder, db
from .models import Book


class BookModelView(ModelView):
    datamodel = SQLAInterface(Book)
    
    list_title = "Livros Cadastrados"
    show_title = "Detalhes do Livro"
    add_title = "Adicionar Livro"
    edit_title = "Editar Livro"
    
    list_columns = ['isbn', 'title', 'author', 'publisher', 'publication_date', 'price', 'available']
    show_columns = ['isbn', 'title', 'author', 'publisher', 'publication_date', 'price', 'available', 'description']
    add_columns = ['isbn', 'title', 'author', 'publisher', 'publication_date', 'price', 'available', 'description']
    edit_columns = ['isbn', 'title', 'author', 'publisher', 'publication_date', 'price', 'available', 'description']
    
    search_columns = ['isbn', 'title', 'author', 'publisher']
    
    label_columns = {
        'isbn': 'ISBN',
        'title': 'Título',
        'author': 'Autor',
        'publisher': 'Editora',
        'publication_date': 'Data de Publicação',
        'price': 'Preço (R$)',
        'available': 'Disponível',
        'description': 'Descrição'
    }
    
    validators_columns = {
        'isbn': [DataRequired(), Length(min=10, max=13)],
        'title': [DataRequired(), Length(min=1, max=200)],
        'author': [DataRequired(), Length(min=1, max=150)],
    }
    
    show_fieldsets = [
        ('Informações Básicas', {'fields': ['isbn', 'title', 'author', 'publisher']}),
        ('Detalhes', {'fields': ['publication_date', 'price', 'available']}),
        ('Descrição', {'fields': ['description'], 'expanded': True}),
    ]
    
    add_fieldsets = [
        ('Informações Básicas', {'fields': ['isbn', 'title', 'author', 'publisher']}),
        ('Detalhes', {'fields': ['publication_date', 'price', 'available']}),
        ('Descrição', {'fields': ['description'], 'expanded': True}),
    ]
    
    edit_fieldsets = [
        ('Informações Básicas', {'fields': ['isbn', 'title', 'author', 'publisher']}),
        ('Detalhes', {'fields': ['publication_date', 'price', 'available']}),
        ('Descrição', {'fields': ['description'], 'expanded': True}),
    ]


# Health check endpoint
from flask_appbuilder import expose, BaseView


class HealthView(BaseView):
    route_base = "/health"
    default_view = "health_check"
    
    @expose("/")
    def health_check(self):
        """Health check endpoint for monitoring"""
        try:
            # Test database connectivity
            db.session.execute('SELECT 1')
            return self.render_template('health.html', status="healthy", database="connected"), 200
        except Exception as e:
            return self.render_template('health.html', status="unhealthy", database=str(e)), 503


# Register views
db.create_all()
appbuilder.add_view(
    BookModelView,
    "Livros",
    icon="fa-book",
    category="Biblioteca",
    category_icon="fa-university"
)

appbuilder.add_view_no_menu(HealthView())
