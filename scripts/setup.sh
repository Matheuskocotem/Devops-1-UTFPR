#!/bin/bash
# Script de setup completo para LibraryTech Solutions
# Executa: Geração de certificados, inicialização do Vault, e start dos containers

set -e  # Exit on error

echo "======================================================"
echo "  LibraryTech Solutions - Setup Completo"
echo "======================================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo -e "${RED}Docker não está instalado. Por favor, instale o Docker primeiro.${NC}"
    exit 1
fi

# Check for Docker Compose (both old and new versions)
if command -v docker-compose &> /dev/null; then
    DOCKER_COMPOSE="docker-compose"
elif docker compose version &> /dev/null; then
    DOCKER_COMPOSE="docker compose"
else
    echo -e "${RED}Docker Compose não está instalado. Por favor, instale o Docker Compose primeiro.${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Docker e Docker Compose detectados${NC}"
echo -e "${GREEN}  Usando: $DOCKER_COMPOSE${NC}"
echo ""

# Step 1: Create necessary directories
echo -e "${YELLOW}[1/6] Criando diretórios necessários...${NC}"
mkdir -p ssl_certs
mkdir -p monitoring/grafana/dashboards
mkdir -p infrastructure/dns/zones
mkdir -p vault/data
chmod +x infrastructure/ssl/generate-cert.sh
chmod +x vault/init-vault.sh
echo -e "${GREEN}✓ Diretórios criados${NC}"
echo ""

# Step 2: Generate SSL certificates
echo -e "${YELLOW}[2/6] Gerando certificados SSL...${NC}"
if [ ! -f ssl_certs/bibliotech.crt ]; then
    bash infrastructure/ssl/generate-cert.sh
    echo -e "${GREEN}✓ Certificados SSL gerados${NC}"
else
    echo -e "${GREEN}✓ Certificados SSL já existem${NC}"
fi
echo ""

# Step 3: Create environment file
echo -e "${YELLOW}[3/6] Criando arquivo de variáveis de ambiente...${NC}"
if [ ! -f .env ]; then
    cat > .env << 'EOF'
# Database Configuration
DB_PASSWORD=librarytech123
POSTGRES_PASSWORD=librarytech123

# Flask Configuration
SECRET_KEY=$(openssl rand -base64 32)
FLASK_ENV=production

# Vault Configuration
VAULT_ROOT_TOKEN=root-token
VAULT_ADDR=http://vault:8200

# Grafana Configuration
GRAFANA_USER=admin
GRAFANA_PASSWORD=admin

# URLs
PRODUCTION_URL=https://bibliotech.com.br
STAGING_URL=https://staging.bibliotech.com.br
EOF
    echo -e "${GREEN}✓ Arquivo .env criado${NC}"
else
    echo -e "${GREEN}✓ Arquivo .env já existe${NC}"
fi
echo ""

# Step 4: Pull Docker images
echo -e "${YELLOW}[4/6] Baixando imagens Docker (pode levar alguns minutos)...${NC}"
$DOCKER_COMPOSE pull
echo -e "${GREEN}✓ Imagens Docker baixadas${NC}"
echo ""

# Step 5: Start containers
echo -e "${YELLOW}[5/6] Iniciando containers...${NC}"
$DOCKER_COMPOSE up -d
echo -e "${GREEN}✓ Containers iniciados${NC}"
echo ""

# Wait for services to be ready
echo -e "${YELLOW}Aguardando serviços iniciarem...${NC}"
sleep 15

# Step 6: Initialize Vault
echo -e "${YELLOW}[6/6] Inicializando HashiCorp Vault...${NC}"
$DOCKER_COMPOSE exec -T vault sh < vault/init-vault.sh || echo "Vault já inicializado ou erro ao inicializar"
echo -e "${GREEN}✓ Vault configurado${NC}"
echo ""

# Check services status
echo -e "${YELLOW}Verificando status dos serviços...${NC}"
$DOCKER_COMPOSE ps
echo ""

# Display access information
echo ""
echo "======================================================"
echo -e "${GREEN}  Setup Completo! Serviços Disponíveis:${NC}"
echo "======================================================"
echo ""
echo "📚 Aplicação Principal:"
echo "   HTTP:  http://localhost:8000"
echo "   HTTPS: https://localhost:443"
echo ""
echo "📊 Monitoramento:"
echo "   Grafana:    http://localhost:3000"
echo "     User: admin / Pass: admin"
echo "   Prometheus: http://localhost:9090"
echo "   Loki:       http://localhost:3100"
echo ""
echo "🔐 Segurança:"
echo "   Vault UI:   http://localhost:8200"
echo "     Token: root-token"
echo ""
echo "💾 Banco de Dados:"
echo "   PostgreSQL: localhost:5432"
echo "     DB: librarytech_db"
echo "     User: librarytech"
echo "     Pass: librarytech123"
echo ""
echo "🌐 Infraestrutura:"
echo "   DNS Server: localhost:53"
echo "   NTP Server: localhost:123"
echo ""
echo "======================================================"
echo ""
echo -e "${YELLOW}Comandos úteis:${NC}"
echo "  Ver logs:         $DOCKER_COMPOSE logs -f [service]"
echo "  Parar serviços:   $DOCKER_COMPOSE stop"
echo "  Reiniciar:        $DOCKER_COMPOSE restart"
echo "  Limpar tudo:      $DOCKER_COMPOSE down -v"
echo ""
echo -e "${GREEN}🎉 LibraryTech Solutions está pronto para uso!${NC}"
echo ""
