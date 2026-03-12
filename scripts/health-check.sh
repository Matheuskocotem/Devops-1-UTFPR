#!/bin/bash
# Script para verificar a saúde de todos os serviços

echo "======================================================"
echo "  LibraryTech - Verificação de Saúde dos Serviços"
echo "======================================================"
echo ""

check_service() {
    local service=$1
    local url=$2
    local name=$3
    
    echo -n "Verificando $name... "
    if curl -f -s -o /dev/null -w "%{http_code}" "$url" | grep -q "200"; then
        echo "✓ OK"
        return 0
    else
        echo "✗ FALHOU"
        return 1
    fi
}

check_port() {
    local service=$1
    local port=$2
    local name=$3
    
    echo -n "Verificando $name (porta $port)... "
    if nc -z localhost $port 2>/dev/null; then
        echo "✓ OK"
        return 0
    else
        echo "✗ FALHOU"
        return 1
    fi
}

total=0
passed=0

# Check Flask App
if check_service "app" "http://localhost:8000/health/" "Flask Application"; then
    ((passed++))
fi
((total++))

# Check Grafana
if check_service "grafana" "http://localhost:3000/api/health" "Grafana"; then
    ((passed++))
fi
((total++))

# Check Prometheus
if check_service "prometheus" "http://localhost:9090/-/healthy" "Prometheus"; then
    ((passed++))
fi
((total++))

# Check Loki
if check_service "loki" "http://localhost:3100/ready" "Loki"; then
    ((passed++))
fi
((total++))

# Check Vault
if check_service "vault" "http://localhost:8200/v1/sys/health" "Vault"; then
    ((passed++))
fi
((total++))

# Check PostgreSQL
if check_port "postgres" "5432" "PostgreSQL"; then
    ((passed++))
fi
((total++))

# Check DNS
if check_port "dns" "53" "DNS Server"; then
    ((passed++))
fi
((total++))

# Check NTP
if check_port "ntp" "123" "NTP Server"; then
    ((passed++))
fi
((total++))

echo ""
echo "======================================================"
echo "  Resultado: $passed/$total serviços funcionando"
echo "======================================================"

# Detect Docker Compose command
if command -v docker-compose &> /dev/null; then
    DOCKER_COMPOSE="docker-compose"
else
    DOCKER_COMPOSE="docker compose"
fi

if [ $passed -eq $total ]; then
    echo "✓ Todos os serviços estão saudáveis!"
    exit 0
else
    echo "⚠ Alguns serviços apresentaram problemas"
    echo "Execute: $DOCKER_COMPOSE ps"
    echo "ou: $DOCKER_COMPOSE logs [service]"
    exit 1
fi
