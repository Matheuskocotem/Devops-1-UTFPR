# LibraryTech Solutions 📚

> Sistema de Gestão de Biblioteca com Infraestrutura Enterprise-Grade

[![Docker](https://img.shields.io/badge/Docker-Compose-blue)](https://www.docker.com/)
[![Python](https://img.shields.io/badge/Python-3.11-green)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-AppBuilder-orange)](https://flask-appbuilder.readthedocs.io/)

## 🎯 Visão Geral

LibraryTech Solutions é mais do que uma aplicação CRUD - é uma demonstração completa de infraestrutura DevOps moderna, implementando:

- ✅ **Observabilidade Completa**: Prometheus + Grafana + Loki
- ✅ **CI/CD Automatizado**: Pipeline GitLab com 5 stages
- ✅ **Segurança Enterprise**: HashiCorp Vault + Network Segmentation
- ✅ **Infraestrutura Completa**: DNS (Bind9), NTP, SSL/TLS
- ✅ **Qualidade**: Testes automatizados + Coverage + Health Checks

## 🚀 Quick Start

### Pré-requisitos

- **Docker** 20.10+ ([Instalar](https://docs.docker.com/get-docker/))
- **Docker Compose** v2.0+ (plugin ou standalone)
- 4GB RAM disponível
- 10GB espaço em disco

### Instalação Rápida

```bash
# 1. Navegue até o diretório do projeto
cd /home/matheuskocotem/Documentos/devops1

# 2. Execute o setup automático
chmod +x scripts/setup.sh
./scripts/setup.sh

# 3. Aguarde 2-3 minutos - O setup irá automaticamente:
#    ✓ Gerar certificados SSL
#    ✓ Criar 5 redes Docker isoladas
#    ✓ Inicializar 15+ serviços
#    ✓ Configurar HashiCorp Vault
#    ✓ Verificar saúde dos serviços
```

## 🌐 Acessar Serviços

Após o setup, acesse os serviços:

| Serviço | URL | Credenciais |
|---------|-----|-------------|
| **Aplicação** | https://localhost ou http://localhost:8000 | admin / admin |
| **Grafana** | http://localhost:3000 | admin / admin |
| **Prometheus** | http://localhost:9090 | - |
| **Vault** | http://localhost:8200 | Token: `root-token` |
| **PostgreSQL** | localhost:5432 | librarytech / librarytech123 |

## ✨ Características Principais

### Aplicação
- **CRUD Completo**: Gestão de livros com 7 campos (ISBN, título, autor, editora, data, preço, disponibilidade)
- **Interface Moderna**: Flask-AppBuilder com tema AdminLTE
- **Validações**: ISBN, preços, e campos obrigatórios
- **API REST**: Endpoints para integração

### Infraestrutura Diferencial

#### 🔍 Observabilidade (Stack Completa)
- **Prometheus**: Coleta de métricas custom da aplicação
- **Grafana**: Dashboards interativos com métricas em tempo real
- **Loki**: Agregação e análise de logs
- **Exporters**: Node, PostgreSQL, e métricas custom

#### 🔐 Segurança Enterprise
- **HashiCorp Vault**: Gerenciamento centralizado de secrets
- **SSL/TLS**: Certificados digitais para HTTPS
- **Network Segmentation**: 5 redes isoladas (frontend, backend, monitoring, data, infrastructure)
- **Policies**: Controle de acesso baseado em políticas

#### 🚀 CI/CD Automatizado
- **GitLab CI**: Pipeline completo com 5 estágios
- **Stages**: Test → Build → Security → Deploy → Monitor
- **Security Scanning**: Trivy para vulnerabilidades
- **Automated Testing**: Pytest com cobertura de código
- **Performance Testing**: K6 para testes de carga

#### 🌐 Infraestrutura Completa
- **DNS Server**: Bind9 para resolução de nomes
- **NTP Server**: Sincronização de tempo
- **Reverse Proxy**: Nginx com SSL termination
- **Container Orchestration**: Docker Compose

## 🏗️ Arquitetura

### Topologia de Rede

```
                                    Internet
                                       |
                                       v
                            ┌──────────────────┐
                            │   Nginx (SSL)    │
                            │  172.20.0.11     │
                            └────────┬─────────┘
                                     │
                        ┌────────────┴────────────┐
                        │  Frontend Network       │
                        │  172.20.0.0/24          │
                        └────────────┬────────────┘
                                     │
                            ┌────────┴─────────┐
                            │  Flask App       │
                            │  172.20.0.10     │
                            └────────┬─────────┘
                                     │
                        ┌────────────┴────────────┐
                        │  Backend Network        │
                        │  172.21.0.0/24          │
                        └────────────┬────────────┘
                                     │
                ┌────────────────────┼────────────────────┐
                │                    │                    │
         ┌──────▼──────┐      ┌─────▼──────┐      ┌─────▼──────┐
         │  Prometheus │      │   Loki     │      │  Grafana   │
         │ 172.22.0.10 │      │172.22.0.12 │      │172.22.0.11 │
         └─────────────┘      └────────────┘      └────────────┘
                │
    ┌───────────┴───────────┐
    │  Monitoring Network   │
    │  172.22.0.0/24        │
    └───────────┬───────────┘
                │
    ┌───────────┴───────────┐
    │  Data Network         │
    │  172.23.0.0/24        │
    └───────────┬───────────┘
                │
         ┌──────┴──────┬────────────┐
         │             │            │
    ┌────▼────┐   ┌────▼────┐  ┌───▼────┐
    │  Vault  │   │PostgreSQL│  │ DNS/NTP│
    │172.23.11│   │172.23.10│  │172.24.*│
    └─────────┘   └─────────┘  └────────┘
```

### Componentes

| Componente | Tecnologia | Porta | Rede |
|------------|------------|-------|------|
| Aplicação | Flask-AppBuilder | 8000 | Frontend/Backend |
| Proxy | Nginx | 80/443 | Frontend |
| Banco de Dados | PostgreSQL 15 | 5432 | Data |
| Secrets | Vault | 8200 | Data |
| Métricas | Prometheus | 9090 | Monitoring |
| Visualização | Grafana | 3000 | Monitoring |
| Logs | Loki | 3100 | Monitoring |
| DNS | Bind9 | 53 | Infrastructure |
| NTP | Chrony | 123 | Infrastructure |

## 🚀 Quick Start

### Pré-requisitos

- Docker 20.10+
- Docker Compose 2.0+
- 4GB RAM disponível
- 10GB espaço em disco

### Instalação Rápida

```bash
# Clone o repositório
git clone <repo-url>
cd devops1

# Execute o setup automatizado
chmod +x scripts/setup.sh
./scripts/setup.sh
```

O script irá:
1. ✓ Criar diretórios necessários
2. ✓ Gerar certificados SSL
3. ✓ Criar arquivo .env
4. ✓ Baixar imagens Docker
5. ✓ Iniciar todos os containers
6. ✓ Configurar Vault com secrets

### Acesso aos Serviços

Após o setup, acesse:

- **Aplicação**: https://localhost (ou http://localhost:8000)
- **Grafana**: http://localhost:3000 (admin/admin)
- **Prometheus**: http://localhost:9090
- **Vault**: http://localhost:8200 (token: root-token)

### Primeiro Login

1. Acesse https://localhost (ou http://localhost:8000)
2. Login com:
   - **Username**: `admin`
   - **Password**: `admin`
3. Navegue para "Biblioteca > Livros"
4. Comece a cadastrar livros!

## 📊 Dashboards e Monitoramento

### Grafana Dashboards

O sistema inclui dashboards pré-configurados:

1. **LibraryTech Overview**
   - Request rate e response time
   - Error rate
   - Database connections
   - Contagem de livros
   - CPU e memória

2. **System Metrics**
   - CPU, memória, disco
   - Network I/O
   - Container stats

3. **Database Performance**
   - Query performance
   - Connection pools
   - Transaction rates

### Alertas Configurados

- ⚠️ **ApplicationDown**: App offline por 2+ minutos
- ⚠️ **HighResponseTime**: Latência > 500ms
- 🚨 **HighErrorRate**: Taxa de erro > 5%
- 🚨 **PostgreSQLDown**: Database offline
- ⚠️ **HighCPUUsage**: CPU > 80%
- ⚠️ **HighMemoryUsage**: Memória > 85%

## 🔐 Segurança

### Vault Secrets

Secrets gerenciados pelo Vault:
- Credenciais do banco de dados
- Flask secret key
- API keys externas
- Certificados (futuro)

### Acessar Vault

```bash
# Via CLI
export VAULT_ADDR='http://localhost:8200'
export VAULT_TOKEN='root-token'
vault kv get secret/librarytech/database

# Via UI
# Acesse http://localhost:8200
# Token: root-token
```

### Network Policies

Redes isoladas por função:
- **Frontend**: Nginx ↔ App
- **Backend**: App ↔ Services
- **Monitoring**: Prometheus/Grafana/Loki
- **Data**: PostgreSQL, Vault
- **Infrastructure**: DNS, NTP

## 🔄 CI/CD Pipeline

### Pipeline Stages

```yaml
test → build → security → deploy → monitor
```

### Configuração GitLab

1. Configure variáveis no GitLab:
   ```
   CI_REGISTRY_USER
   CI_REGISTRY_PASSWORD
   SSH_PRIVATE_KEY
   STAGING_SERVER
   PRODUCTION_SERVER
   ```

2. Push para branch:
   - `develop`: Deploy automático para staging
   - `main`: Deploy manual para production
   - `tags`: Release versioning

### Executar Testes Localmente

```bash
# Testes unitários
pytest tests/ -v

# Com cobertura
pytest tests/ --cov=app --cov-report=html

# Apenas testes rápidos
pytest tests/ -m "not slow"
```

## 🛠️ Scripts Úteis

### Setup Completo
```bash
./scripts/setup.sh
```

### Health Check
```bash
chmod +x scripts/health-check.sh
./scripts/health-check.sh
```

### Backup
```bash
chmod +x scripts/backup.sh
./scripts/backup.sh
```

### Logs
```bash
# Todos os serviços
docker-compose logs -f

# Serviço específico
docker-compose logs -f app
docker-compose logs -f postgres
docker-compose logs -f grafana
```

### Restart Serviços
```bash
# Todos
docker-compose restart

# Específico
docker-compose restart app
```

## 📈 Métricas Custom

A aplicação exporta métricas custom:

```python
# Total de livros
librarytech_books_total

# Livros disponíveis
librarytech_books_available

# Operações em livros
librarytech_book_operations_total{operation="create|update|delete|view"}

# Requests API
librarytech_api_requests_total{endpoint, method, status}

# Duração de queries
librarytech_database_query_duration_seconds
```

## 🧪 Testes

### Estrutura de Testes

```
tests/
├── conftest.py           # Fixtures
├── test_models.py        # Testes de modelo
└── test_app.py           # Testes de integração
```

### Executar

```bash
# Todos os testes
pytest

# Com verbose
pytest -v

# Com cobertura
pytest --cov=app

# Apenas unit tests
pytest -m unit

# Apenas integration tests
pytest -m integration
```

## 📝 Desenvolvimento

### Adicionar Novo Livro via CLI

```python
docker-compose exec app python << EOF
from app import db
from app.models import Book
from datetime import date

book = Book(
    isbn='9788535902778',
    title='Clean Code',
    author='Robert C. Martin',
    publisher='Prentice Hall',
    publication_date=date(2008, 8, 1),
    price=89.90,
    available=True
)

db.session.add(book)
db.session.commit()
print(f"Livro criado: {book.title}")
EOF
```

### Conectar ao Banco de Dados

```bash
docker-compose exec postgres psql -U librarytech librarytech_db

# Listar tabelas
\dt

# Consultar livros
SELECT * FROM book;
```

## 🔧 Troubleshooting

### Serviço não inicia

```bash
# Ver logs
docker-compose logs [service]

# Verificar status
docker-compose ps

# Restart
docker-compose restart [service]
```

### Erro de permissão

```bash
# Fix permissions
sudo chown -R $USER:$USER .
chmod +x scripts/*.sh
```

### Vault não inicializa

```bash
# Restart Vault
docker-compose restart vault

# Re-run init
docker-compose exec vault sh < vault/init-vault.sh
```

### Grafana sem dados

```bash
# Verificar Prometheus targets
# Acesse: http://localhost:9090/targets

# Verificar logs
docker-compose logs prometheus
docker-compose logs grafana
```

## 📚 Documentação Adicional

- [Flask-AppBuilder](https://flask-appbuilder.readthedocs.io/)
- [Prometheus](https://prometheus.io/docs/)
- [Grafana](https://grafana.com/docs/)
- [HashiCorp Vault](https://www.vaultproject.io/docs)
- [Docker Compose](https://docs.docker.com/compose/)

## 🎓 Diferenciais Acadêmicos

Este projeto demonstra:

1. ✅ **Observabilidade Completa**: Prometheus + Grafana + Loki
2. ✅ **CI/CD Automatizado**: GitLab pipeline com 5 estágios
3. ✅ **Segurança Enterprise**: Vault + SSL + Network Segmentation
4. ✅ **Infraestrutura DNS/NTP**: Serviços fundamentais
5. ✅ **Testes Automatizados**: Unit + Integration + Coverage
6. ✅ **Containerização**: Docker multi-stage builds
7. ✅ **High Availability**: Health checks e auto-restart
8. ✅ **Documentação Completa**: README + Comentários + Diagramas

## 📄 Licença

Este projeto é para fins educacionais - LibraryTech Solutions.

## 👥 Autor

Desenvolvido como projeto acadêmico de DevOps avançado.

---

**LibraryTech Solutions** - Gestão de Biblioteca com Infraestrutura Enterprise 📚🚀
