"""
Configuração de testes para LibraryTech
"""
import pytest
import os
from app import app as flask_app, db


@pytest.fixture
def app():
    """Cria uma instância da aplicação para testes"""
    # Configura para ambiente de teste
    flask_app.config.update({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': os.getenv(
            'TEST_DATABASE_URL',
            'sqlite:///:memory:'
        ),
        'WTF_CSRF_ENABLED': False,
        'SECRET_KEY': 'test-secret-key'
    })
    
    # Cria as tabelas
    with flask_app.app_context():
        db.create_all()
        yield flask_app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    """Cria um cliente de teste"""
    return app.test_client()


@pytest.fixture
def runner(app):
    """Cria um runner CLI de teste"""
    return app.test_cli_runner()
