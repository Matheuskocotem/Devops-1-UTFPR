#!/bin/bash
# Script para backup completo do sistema LibraryTech

BACKUP_DIR="./backups/$(date +%Y%m%d_%H%M%S)"
mkdir -p "$BACKUP_DIR"

echo "======================================================"
echo "  LibraryTech - Backup do Sistema"
echo "======================================================"
echo ""
echo "Diretório de backup: $BACKUP_DIR"
echo ""

# Detect Docker Compose command
if command -v docker-compose &> /dev/null; then
    DOCKER_COMPOSE="docker-compose"
else
    DOCKER_COMPOSE="docker compose"
fi

# Backup do banco de dados
echo "[1/4] Fazendo backup do PostgreSQL..."
$DOCKER_COMPOSE exec -T postgres pg_dump -U librarytech librarytech_db > "$BACKUP_DIR/database.sql"
echo "✓ Backup do banco de dados concluído"

# Backup dos volumes Docker
echo "[2/4] Fazendo backup dos volumes..."
docker run --rm -v devops1_postgres_data:/data -v $(pwd)/$BACKUP_DIR:/backup alpine tar czf /backup/postgres_data.tar.gz -C /data .
docker run --rm -v devops1_vault_data:/data -v $(pwd)/$BACKUP_DIR:/backup alpine tar czf /backup/vault_data.tar.gz -C /data .
docker run --rm -v devops1_grafana_data:/data -v $(pwd)/$BACKUP_DIR:/backup alpine tar czf /backup/grafana_data.tar.gz -C /data .
echo "✓ Backup dos volumes concluído"

# Backup das configurações
echo "[3/4] Fazendo backup das configurações..."
tar czf "$BACKUP_DIR/configs.tar.gz" \
    config.py \
    docker-compose.yml \
    monitoring/ \
    infrastructure/ \
    vault/policies/
echo "✓ Backup das configurações concluído"

# Criar arquivo de informações
echo "[4/4] Criando arquivo de informações..."
cat > "$BACKUP_DIR/backup_info.txt" << EOF
LibraryTech Backup Information
==============================
Date: $(date)
Hostname: $(hostname)
Docker Version: $(docker --version)
Docker Compose Version: $(docker-compose --version)

Services Status:
$($DOCKER_COMPOSE ps)

Backup Contents:
- database.sql: PostgreSQL database dump
- postgres_data.tar.gz: PostgreSQL data volume
- vault_data.tar.gz: Vault data volume
- grafana_data.tar.gz: Grafana data volume
- configs.tar.gz: Configuration files

To restore:
1. Extract configs.tar.gz
2. Run: $DOCKER_COMPOSE up -d
3. Restore database: $DOCKER_COMPOSE exec -T postgres psql -U librarytech librarytech_db < database.sql
4. Extract volume backups to appropriate locations
EOF
echo "✓ Arquivo de informações criado"

echo ""
echo "======================================================"
echo "✓ Backup completo realizado com sucesso!"
echo "======================================================"
echo "Localização: $BACKUP_DIR"
echo ""
