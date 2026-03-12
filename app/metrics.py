"""
Custom metrics for LibraryTech Solutions
Exporta métricas específicas da aplicação para Prometheus
"""
from prometheus_client import Counter, Gauge, Histogram
from app import db
from app.models import Book


# Counters
book_operations = Counter(
    'librarytech_book_operations_total',
    'Total number of book operations',
    ['operation']  # create, update, delete, view
)

api_requests = Counter(
    'librarytech_api_requests_total',
    'Total number of API requests',
    ['endpoint', 'method', 'status']
)

# Gauges
books_total = Gauge(
    'librarytech_books_total',
    'Total number of books in the library'
)

books_available = Gauge(
    'librarytech_books_available',
    'Number of available books'
)

database_connections = Gauge(
    'librarytech_database_connections',
    'Number of active database connections'
)

# Histograms
query_duration = Histogram(
    'librarytech_database_query_duration_seconds',
    'Time spent on database queries',
    ['query_type']
)


def update_book_metrics():
    """Update book-related metrics"""
    try:
        total = db.session.query(Book).count()
        available = db.session.query(Book).filter_by(available=True).count()
        
        books_total.set(total)
        books_available.set(available)
    except Exception as e:
        print(f"Error updating book metrics: {e}")


def record_book_operation(operation: str):
    """Record a book operation (create, update, delete, view)"""
    book_operations.labels(operation=operation).inc()
    update_book_metrics()


def record_api_request(endpoint: str, method: str, status: int):
    """Record an API request"""
    api_requests.labels(endpoint=endpoint, method=method, status=status).inc()
