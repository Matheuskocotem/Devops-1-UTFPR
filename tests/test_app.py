"""
Testes de integração para a aplicação LibraryTech
"""
import pytest


def test_health_endpoint(client):
    """Testa o endpoint de health check"""
    response = client.get('/health/')
    assert response.status_code in [200, 503]  # 200 se saudável, 503 se não


def test_home_page(client):
    """Testa acesso à página inicial"""
    response = client.get('/')
    # Pode redirecionar para login, então aceita 200 ou 302
    assert response.status_code in [200, 302, 401]


def test_metrics_endpoint(client):
    """Testa o endpoint de métricas do Prometheus"""
    response = client.get('/metrics')
    assert response.status_code == 200
    assert b'flask_http_request' in response.data or b'python_info' in response.data
