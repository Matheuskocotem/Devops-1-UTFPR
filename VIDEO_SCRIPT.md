# LibraryTech Solutions - Roteiro para Vídeo de Apresentação

## Informações do Projeto
- **Título**: LibraryTech Solutions - Sistema de Biblioteca com Infraestrutura Enterprise
- **Duração sugerida**: 10-15 minutos
- **Objetivo**: Demonstrar aplicação CRUD completa com diferenciais de infraestrutura DevOps

---

## PARTE 1: INTRODUÇÃO (2 minutos)

### Slide 1: Apresentação
```
[TELA: Logo LibraryTech]
"Olá, apresento o LibraryTech Solutions, um sistema completo de gestão 
de biblioteca desenvolvido com foco em infraestrutura moderna e práticas 
DevOps profissionais."
```

### Slide 2: Visão Geral
```
[TELA: Diagrama de arquitetura]
"O projeto não é apenas uma aplicação CRUD, mas uma demonstração completa 
de infraestrutura enterprise, incluindo:"

• Observabilidade completa (Prometheus + Grafana + Loki)
• CI/CD automatizado com GitLab
• Segurança enterprise com HashiCorp Vault
• Network segmentation com 5 redes isoladas
• Infraestrutura DNS e NTP
• SSL/TLS com certificados digitais
```

---

## PARTE 2: DEMONSTRAÇÃO DA APLICAÇÃO (3 minutos)

### Demo 1: Interface Principal
```
[TELA: Browser em https://localhost]

"A aplicação é construída com Flask-AppBuilder, oferecendo uma interface 
profissional baseada em AdminLTE."

AÇÕES:
1. Mostrar página de login
2. Fazer login (mostrar autenticação)
3. Navegar até "Biblioteca > Livros"
```

### Demo 2: CRUD de Livros
```
[TELA: Lista de livros]

"Vamos demonstrar o CRUD completo de livros."

AÇÕES:
1. Clicar em "Adicionar Livro"
2. Preencher formulário:
   - ISBN: 9788535902778
   - Título: Clean Code
   - Autor: Robert C. Martin
   - Editora: Prentice Hall
   - Data: 01/08/2008
   - Preço: 89.90
   - Disponível: Sim
3. Salvar e mostrar validações funcionando
4. Editar um livro existente
5. Mostrar busca/filtros
```

---

## PARTE 3: OBSERVABILIDADE (3 minutos)

### Demo 3: Grafana Dashboards
```
[TELA: http://localhost:3000]

"Um diferencial importante é a observabilidade completa."

AÇÕES:
1. Login no Grafana (admin/admin)
2. Abrir dashboard "LibraryTech Overview"
3. Mostrar métricas em tempo real:
   - Request rate
   - Response time (95th percentile)
   - Error rate
   - Database connections
   - Total de livros no sistema
   - CPU e memória
```

### Demo 4: Prometheus Metrics
```
[TELA: http://localhost:9090]

"O Prometheus coleta métricas de todos os componentes."

AÇÕES:
1. Mostrar targets ativos
2. Executar query: librarytech_books_total
3. Executar query: flask_http_request_duration_seconds
4. Mostrar gráfico de métricas
```

### Demo 5: Logs com Loki
```
[TELA: Grafana > Explore > Loki]

"Os logs são agregados centralmente com Loki."

AÇÕES:
1. Abrir Explore no Grafana
2. Selecionar datasource Loki
3. Query: {container="librarytech-app"}
4. Mostrar logs em tempo real
5. Filtrar por erro ou warning
```

---

## PARTE 4: SEGURANÇA (2 minutos)

### Demo 6: HashiCorp Vault
```
[TELA: http://localhost:8200]

"A segurança é garantida com HashiCorp Vault para gerenciamento de secrets."

AÇÕES:
1. Login no Vault (token: root-token)
2. Navegar até secret/librarytech/
3. Mostrar secrets:
   - database (credenciais criptografadas)
   - flask (secret key)
   - api (API keys)
4. Mostrar policies de acesso
```

### Demo 7: Network Segmentation
```
[TELA: Terminal]

"O sistema utiliza 5 redes Docker isoladas."

COMANDOS:
$ docker network ls | grep librarytech
$ docker network inspect devops1_frontend
$ docker network inspect devops1_monitoring

"Cada camada tem sua própria rede, aumentando a segurança."
```

---

## PARTE 5: CI/CD (2 minutos)

### Demo 8: Pipeline GitLab
```
[TELA: .gitlab-ci.yml no editor]

"O pipeline CI/CD automatiza todo o processo de deploy."

MOSTRAR:
1. Estrutura do pipeline (5 stages)
2. Stage TEST: lint, unit tests, integration tests
3. Stage BUILD: Docker build e push
4. Stage SECURITY: Trivy scan, dependency check
5. Stage DEPLOY: staging automático, production manual
6. Stage MONITOR: health check, performance test
```

### Demo 9: Testes Automatizados
```
[TELA: Terminal]

"Testes garantem qualidade do código."

COMANDOS:
$ docker-compose exec app pytest tests/ -v --cov=app

MOSTRAR:
- Testes passando
- Cobertura de código
- Relatório HTML
```

---

## PARTE 6: INFRAESTRUTURA (2 minutos)

### Demo 10: Serviços de Infraestrutura
```
[TELA: Terminal]

"Infraestrutura completa com DNS e NTP."

COMANDOS:
$ docker-compose ps
$ docker-compose logs dns | head -20
$ docker-compose logs ntp | head -10

"DNS resolve bibliotech.com.br internamente"
"NTP sincroniza tempo entre todos containers"
```

### Demo 11: SSL/TLS
```
[TELA: Browser]

"Segurança com SSL/TLS habilitado."

AÇÕES:
1. Acessar https://localhost
2. Mostrar certificado digital
3. Mostrar informações do certificado
4. Explicar geração automática via script
```

### Demo 12: Health Checks
```
[TELA: Terminal]

"Monitoramento automático de saúde dos serviços."

COMANDOS:
$ bash scripts/health-check.sh

MOSTRAR:
- Verificação de todos serviços
- Status de cada componente
- Relatório final
```

---

## PARTE 7: DEMONSTRAÇÃO TÉCNICA (1 minuto)

### Demo 13: Docker Compose
```
[TELA: docker-compose.yml no editor]

"Orquestração completa de 15+ serviços."

DESTACAR:
- Networks customizadas
- Volumes persistentes
- Health checks configurados
- Environment variables
- Dependencies entre serviços
```

---

## PARTE 8: BACKUP E RECUPERAÇÃO (1 minuto)

### Demo 14: Sistema de Backup
```
[TELA: Terminal]

"Sistema completo de backup."

COMANDOS:
$ bash scripts/backup.sh

MOSTRAR:
- Backup do PostgreSQL
- Backup dos volumes
- Backup das configurações
- Arquivo de informações do backup
```

---

## PARTE 9: CONCLUSÃO (1 minuto)

### Slide Final: Diferenciais Implementados
```
[TELA: Lista de features]

"Diferenciais implementados no LibraryTech:"

✅ OBSERVABILIDADE
   - Prometheus + Grafana + Loki
   - Métricas custom da aplicação
   - Dashboards pré-configurados
   - Alertas automatizados

✅ CI/CD
   - Pipeline GitLab completo
   - Testes automatizados
   - Security scanning
   - Deploy automatizado

✅ SEGURANÇA
   - HashiCorp Vault
   - Network segmentation (5 redes)
   - SSL/TLS
   - Policies e RBAC

✅ INFRAESTRUTURA
   - DNS (Bind9)
   - NTP
   - Reverse Proxy (Nginx)
   - 15+ serviços orquestrados

✅ QUALIDADE
   - Testes unitários + integração
   - Cobertura de código
   - Health checks
   - Backup automatizado
```

### Encerramento
```
"O LibraryTech Solutions demonstra não apenas uma aplicação funcional,
mas uma infraestrutura completa pronta para produção, seguindo as
melhores práticas DevOps modernas."

"Todo o código está documentado e pode ser executado com um único
comando: bash scripts/setup.sh"

"Obrigado pela atenção!"
```

---

## CHECKLIST PRÉ-GRAVAÇÃO

### Ambiente
- [ ] Todos containers rodando: `docker-compose ps`
- [ ] Grafana com dados: verificar dashboards
- [ ] Banco com livros de exemplo
- [ ] Vault inicializado
- [ ] SSL funcionando
- [ ] Health checks OK

### Browser
- [ ] Limpar histórico e cookies
- [ ] Zoom adequado (125-150%)
- [ ] Abrir abas: localhost, Grafana, Prometheus, Vault
- [ ] Preparar credenciais

### Terminal
- [ ] Fonte legível (tamanho 14+)
- [ ] Tema com bom contraste
- [ ] Prompt simples
- [ ] Histórico limpo

### Código
- [ ] VS Code com tema claro
- [ ] Arquivos principais abertos
- [ ] Remover arquivos desnecessários
- [ ] README.md completo

---

## COMANDOS DE REFERÊNCIA RÁPIDA

```bash
# Iniciar tudo
bash scripts/setup.sh

# Verificar saúde
bash scripts/health-check.sh

# Ver logs
docker-compose logs -f app

# Backup
bash scripts/backup.sh

# Testes
pytest tests/ -v --cov=app

# Acessar serviços
# App:        https://localhost
# Grafana:    http://localhost:3000
# Prometheus: http://localhost:9090
# Vault:      http://localhost:8200
```

---

## DICAS DE APRESENTAÇÃO

1. **Ritmo**: Fale devagar e claramente
2. **Pausas**: Dê tempo para o público absorver cada demo
3. **Contexto**: Sempre explique "por quê" antes de mostrar "como"
4. **Problemas**: Se algo falhar, tenha prints/screenshots de backup
5. **Tempo**: Pratique para manter em 12-15 minutos
6. **Energia**: Demonstre entusiasmo pelo projeto

---

**Boa apresentação! 🚀**
