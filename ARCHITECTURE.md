# LibraryTech Solutions - Arquitetura e Topologia

## Diagrama de Arquitetura

### Visão Geral em Camadas

```
┌─────────────────────────────────────────────────────────────────┐
│                        PRESENTATION LAYER                        │
│                                                                  │
│  ┌──────────────┐      ┌──────────────┐      ┌──────────────┐ │
│  │   Browser    │──────▶│  Nginx SSL   │──────▶│   Grafana    │ │
│  │  (HTTPS)     │      │   Reverse    │      │  Dashboards  │ │
│  └──────────────┘      │    Proxy     │      └──────────────┘ │
│                        └──────────────┘                         │
└─────────────────────────────┬───────────────────────────────────┘
                              │
┌─────────────────────────────▼───────────────────────────────────┐
│                      APPLICATION LAYER                           │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │          Flask-AppBuilder Application                     │  │
│  │                                                            │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐         │  │
│  │  │   Models   │  │   Views    │  │   API      │         │  │
│  │  │   (Books)  │  │  (CRUD)    │  │  Endpoints │         │  │
│  │  └────────────┘  └────────────┘  └────────────┘         │  │
│  │                                                            │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐         │  │
│  │  │  Metrics   │  │   Vault    │  │   Health   │         │  │
│  │  │  Exporter  │  │ Integration│  │   Checks   │         │  │
│  │  └────────────┘  └────────────┘  └────────────┘         │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────┬───────────────────────────────────┘
                              │
┌─────────────────────────────▼───────────────────────────────────┐
│                       DATA & SECRETS LAYER                       │
│                                                                  │
│  ┌──────────────┐      ┌──────────────┐      ┌──────────────┐ │
│  │  PostgreSQL  │      │    Vault     │      │   Volumes    │ │
│  │   Database   │      │   Secrets    │      │  (Persistent)│ │
│  │              │      │  Management  │      │              │ │
│  └──────────────┘      └──────────────┘      └──────────────┘ │
└─────────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────▼───────────────────────────────────┐
│                     OBSERVABILITY LAYER                          │
│                                                                  │
│  ┌──────────────┐      ┌──────────────┐      ┌──────────────┐ │
│  │  Prometheus  │◀─────│   Exporters  │      │     Loki     │ │
│  │   (Metrics)  │      │  Node/PG/App │      │    (Logs)    │ │
│  └──────┬───────┘      └──────────────┘      └──────▲───────┘ │
│         │                                            │          │
│         └──────────────────┬────────────────────────┘          │
│                            │                                    │
│                    ┌───────▼────────┐                          │
│                    │    Grafana     │                          │
│                    │  Visualization │                          │
│                    └────────────────┘                          │
└─────────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────▼───────────────────────────────────┐
│                   INFRASTRUCTURE LAYER                           │
│                                                                  │
│  ┌──────────────┐      ┌──────────────┐      ┌──────────────┐ │
│  │  DNS Server  │      │  NTP Server  │      │   Docker     │ │
│  │   (Bind9)    │      │   (Chrony)   │      │   Network    │ │
│  │              │      │              │      │   Isolation  │ │
│  └──────────────┘      └──────────────┘      └──────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

## Topologia de Rede Detalhada

### Network Segmentation

```
                    ┌─────────────────────────┐
                    │    INTERNET / USER      │
                    └───────────┬─────────────┘
                                │
                                │ Port 80/443
                                ▼
                    ┌───────────────────────┐
                    │   Nginx Reverse Proxy │
                    │    172.20.0.11        │
                    │   [SSL Termination]   │
                    └───────────┬───────────┘
                                │
                    ┌───────────┴────────────┐
                    │   Frontend Network     │
                    │    172.20.0.0/24       │
                    └───────────┬────────────┘
                                │
                    ┌───────────▼────────────┐
                    │   Flask Application    │
                    │     172.20.0.10        │
                    │     172.21.0.10        │
                    └───────────┬────────────┘
                                │
        ┌───────────────────────┼───────────────────────┐
        │                       │                       │
┌───────▼────────┐   ┌─────────▼────────┐   ┌─────────▼────────┐
│ Backend Network│   │Monitoring Network│   │   Data Network   │
│ 172.21.0.0/24  │   │ 172.22.0.0/24    │   │  172.23.0.0/24   │
└───────┬────────┘   └─────────┬────────┘   └─────────┬────────┘
        │                      │                       │
        │                      │                       │
┌───────▼────────┐   ┌─────────▼────────┐   ┌─────────▼────────┐
│  Prometheus    │   │    Grafana       │   │   PostgreSQL     │
│  172.22.0.10   │   │   172.22.0.11    │   │   172.23.0.10    │
│  172.21.0.20   │   │                  │   │                  │
└────────────────┘   └──────────────────┘   └──────────────────┘
        │                      │                       │
        │            ┌─────────▼────────┐   ┌─────────▼────────┐
        │            │       Loki       │   │      Vault       │
        │            │   172.22.0.12    │   │   172.23.0.11    │
        │            └──────────────────┘   └──────────────────┘
        │
┌───────▼────────┐
│   Promtail     │
│  172.22.0.13   │
└────────────────┘
        │
┌───────▼────────┐
│ Node Exporter  │
│  172.22.0.14   │
└────────────────┘
        │
┌───────▼────────┐
│  PG Exporter   │
│  172.22.0.15   │
│  172.23.0.20   │
└────────────────┘

                    ┌─────────────────────────┐
                    │ Infrastructure Network  │
                    │    172.24.0.0/24        │
                    └───────────┬─────────────┘
                                │
                    ┌───────────┴────────────┐
                    │                        │
            ┌───────▼────────┐   ┌──────────▼────────┐
            │   DNS Server   │   │    NTP Server     │
            │  172.24.0.10   │   │   172.24.0.11     │
            │    (Bind9)     │   │    (Chrony)       │
            └────────────────┘   └───────────────────┘
```

## Fluxo de Dados

### Request Flow

```
1. User Request
   │
   ├─▶ Browser HTTPS Request
   │   └─▶ DNS Resolution (bibliotech.com.br → 172.20.0.11)
   │
2. SSL Termination
   │
   ├─▶ Nginx (172.20.0.11)
   │   ├─▶ SSL/TLS Handshake
   │   └─▶ Decrypt HTTPS → HTTP
   │
3. Application Processing
   │
   ├─▶ Flask App (172.20.0.10)
   │   ├─▶ Authentication Check
   │   ├─▶ Vault Secret Retrieval (172.23.0.11)
   │   ├─▶ Database Query (172.23.0.10)
   │   └─▶ Generate Response
   │
4. Metrics Collection
   │
   ├─▶ Prometheus Scrape (172.22.0.10)
   │   ├─▶ App Metrics (/metrics)
   │   ├─▶ Node Metrics (172.22.0.14)
   │   └─▶ PostgreSQL Metrics (172.22.0.15)
   │
5. Log Aggregation
   │
   ├─▶ Promtail (172.22.0.13)
   │   ├─▶ Collect Container Logs
   │   └─▶ Ship to Loki (172.22.0.12)
   │
6. Visualization
   │
   └─▶ Grafana (172.22.0.11)
       ├─▶ Query Prometheus
       ├─▶ Query Loki
       └─▶ Render Dashboards
```

### Data Flow

```
┌──────────────┐
│   User Data  │
└──────┬───────┘
       │
       ▼
┌──────────────┐      ┌──────────────┐
│  Flask Form  │─────▶│  Validation  │
└──────┬───────┘      └──────────────┘
       │
       ▼
┌──────────────┐      ┌──────────────┐
│   SQLAlchemy │─────▶│  PostgreSQL  │
│     ORM      │      │   Database   │
└──────┬───────┘      └──────────────┘
       │
       ├─────────────────┐
       │                 │
       ▼                 ▼
┌──────────────┐  ┌─────────────┐
│   Metrics    │  │    Logs     │
│  (Prometheus)│  │   (Loki)    │
└──────────────┘  └─────────────┘
       │                 │
       └────────┬────────┘
                ▼
         ┌──────────────┐
         │   Grafana    │
         │  Dashboards  │
         └──────────────┘
```

## CI/CD Pipeline Flow

```
┌────────────────────────────────────────────────────────────────┐
│                        DEVELOPER                                │
│                            │                                    │
│                    git push │                                   │
└────────────────────────────┼────────────────────────────────────┘
                             ▼
┌────────────────────────────────────────────────────────────────┐
│                      GITLAB CI/CD                               │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │  Stage 1: TEST                                           │ │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐     │ │
│  │  │    Lint     │  │ Unit Tests  │  │ Integration │     │ │
│  │  │   (flake8)  │  │  (pytest)   │  │    Tests    │     │ │
│  │  └─────────────┘  └─────────────┘  └─────────────┘     │ │
│  └────────────────────────┬─────────────────────────────────┘ │
│                           ▼                                    │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │  Stage 2: BUILD                                          │ │
│  │  ┌─────────────────────────────────────────────────┐    │ │
│  │  │  Docker Build                                    │    │ │
│  │  │  - Multi-stage Dockerfile                        │    │ │
│  │  │  - Tag: $CI_COMMIT_SHA                          │    │ │
│  │  │  - Push to Registry                             │    │ │
│  │  └─────────────────────────────────────────────────┘    │ │
│  └────────────────────────┬─────────────────────────────────┘ │
│                           ▼                                    │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │  Stage 3: SECURITY                                       │ │
│  │  ┌─────────────┐  ┌─────────────┐                       │ │
│  │  │   Trivy     │  │   Safety    │                       │ │
│  │  │ Image Scan  │  │ Dependency  │                       │ │
│  │  │             │  │    Check    │                       │ │
│  │  └─────────────┘  └─────────────┘                       │ │
│  └────────────────────────┬─────────────────────────────────┘ │
│                           ▼                                    │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │  Stage 4: DEPLOY                                         │ │
│  │  ┌─────────────┐           ┌─────────────┐             │ │
│  │  │  Staging    │           │ Production  │             │ │
│  │  │  (develop)  │           │   (main)    │             │ │
│  │  │  Auto       │           │   Manual    │             │ │
│  │  └─────────────┘           └─────────────┘             │ │
│  └────────────────────────┬─────────────────────────────────┘ │
│                           ▼                                    │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │  Stage 5: MONITOR                                        │ │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐     │ │
│  │  │   Health    │  │ Performance │  │   Metrics   │     │ │
│  │  │   Check     │  │    Test     │  │   Verify    │     │ │
│  │  │   (curl)    │  │    (k6)     │  │  (Grafana)  │     │ │
│  │  └─────────────┘  └─────────────┘  └─────────────┘     │ │
│  └──────────────────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────────────────┘
```

## Secrets Management Flow

```
┌────────────────────────────────────────────────────────────────┐
│                    SECRETS LIFECYCLE                            │
│                                                                 │
│  1. INITIALIZATION                                              │
│     ┌──────────────┐                                           │
│     │  init-vault  │                                           │
│     │    script    │                                           │
│     └──────┬───────┘                                           │
│            │                                                    │
│            ▼                                                    │
│     ┌──────────────┐                                           │
│     │    Vault     │                                           │
│     │   Server     │                                           │
│     └──────┬───────┘                                           │
│            │                                                    │
│  2. STORAGE                                                     │
│            ├─▶ secret/librarytech/database                     │
│            ├─▶ secret/librarytech/flask                        │
│            └─▶ secret/librarytech/api                          │
│                                                                 │
│  3. ACCESS CONTROL                                              │
│     ┌──────────────┐                                           │
│     │   Policies   │                                           │
│     │  - App Policy│                                           │
│     │  - Admin     │                                           │
│     └──────┬───────┘                                           │
│            │                                                    │
│  4. AUTHENTICATION                                              │
│     ┌──────────────┐                                           │
│     │   AppRole    │                                           │
│     │  Role ID +   │                                           │
│     │  Secret ID   │                                           │
│     └──────┬───────┘                                           │
│            │                                                    │
│  5. CONSUMPTION                                                 │
│            ▼                                                    │
│     ┌──────────────┐      ┌──────────────┐                    │
│     │  Flask App   │─────▶│  Database    │                    │
│     │              │      │  Connection  │                    │
│     └──────────────┘      └──────────────┘                    │
└────────────────────────────────────────────────────────────────┘
```

## High Availability Design

```
┌────────────────────────────────────────────────────────────────┐
│                    AVAILABILITY FEATURES                        │
│                                                                 │
│  Health Checks                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │
│  │   HTTP GET   │  │  CMD check   │  │   Interval   │        │
│  │  /health/    │  │  pg_isready  │  │    30s       │        │
│  └──────────────┘  └──────────────┘  └──────────────┘        │
│                                                                 │
│  Auto Restart                                                   │
│  ┌──────────────────────────────────────────────────┐         │
│  │  restart: unless-stopped                          │         │
│  │  - Restart on failure                             │         │
│  │  - Persist across reboots                        │         │
│  └──────────────────────────────────────────────────┘         │
│                                                                 │
│  Persistent Storage                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │
│  │  postgres_   │  │   vault_     │  │   grafana_   │        │
│  │    data      │  │    data      │  │     data     │        │
│  └──────────────┘  └──────────────┘  └──────────────┘        │
│                                                                 │
│  Monitoring & Alerts                                            │
│  ┌──────────────────────────────────────────────────┐         │
│  │  - ApplicationDown (2min threshold)               │         │
│  │  - HighErrorRate (5% threshold)                  │         │
│  │  - DatabaseDown (1min threshold)                 │         │
│  └──────────────────────────────────────────────────┘         │
└────────────────────────────────────────────────────────────────┘
```

## Diferenciais Técnicos

### 1. Observabilidade
- ✅ Métricas: Prometheus com exporters custom
- ✅ Logs: Loki com agregação centralizada
- ✅ Visualização: Grafana com dashboards pré-configurados
- ✅ Alerting: Regras de alerta para SLA

### 2. Segurança
- ✅ Secrets: HashiCorp Vault com AppRole
- ✅ Network: 5 redes isoladas por função
- ✅ SSL/TLS: Certificados digitais
- ✅ Scanning: Trivy para vulnerabilidades

### 3. Automação
- ✅ CI/CD: GitLab pipeline completo
- ✅ Testing: Unitários + Integração + Coverage
- ✅ Deploy: Automatizado para staging
- ✅ Monitoring: Health checks automatizados

### 4. Infraestrutura
- ✅ DNS: Bind9 para resolução de nomes
- ✅ NTP: Sincronização de tempo
- ✅ Proxy: Nginx com SSL termination
- ✅ Orquestração: Docker Compose

---

**Documentação gerada automaticamente para LibraryTech Solutions**
