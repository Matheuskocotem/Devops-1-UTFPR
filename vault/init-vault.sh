#!/bin/bash
# Script para inicializar o Vault com secrets do LibraryTech

VAULT_ADDR=${VAULT_ADDR:-"http://localhost:8200"}
VAULT_TOKEN=${VAULT_TOKEN:-"root-token"}

echo "Inicializando Vault para LibraryTech Solutions..."

# Set vault address and token
export VAULT_ADDR
export VAULT_TOKEN

# Wait for Vault to be ready
echo "Aguardando Vault iniciar..."
until vault status > /dev/null 2>&1; do
  sleep 2
done

echo "Vault está pronto!"

# Enable secrets engine
echo "Habilitando secrets engine KV v2..."
vault secrets enable -version=2 -path=secret kv || echo "Secrets engine já habilitado"

# Create policies
echo "Criando policies..."
vault policy write librarytech-app /vault/policies/librarytech-app-policy.hcl
vault policy write admin /vault/policies/admin-policy.hcl

# Store database credentials
echo "Armazenando credenciais do banco de dados..."
vault kv put secret/librarytech/database \
  username=librarytech \
  password=librarytech123 \
  host=postgres \
  port=5432 \
  database=librarytech_db

# Store Flask secret key
echo "Armazenando Flask secret key..."
vault kv put secret/librarytech/flask \
  secret_key=$(openssl rand -base64 32)

# Store API keys (exemplo)
echo "Armazenando API keys..."
vault kv put secret/librarytech/api \
  grafana_api_key=example-api-key \
  external_api_key=example-external-key

# Enable AppRole auth
echo "Habilitando AppRole authentication..."
vault auth enable approle || echo "AppRole já habilitado"

# Create AppRole for application
echo "Criando AppRole para aplicação..."
vault write auth/approle/role/librarytech-app \
  token_policies="librarytech-app" \
  token_ttl=1h \
  token_max_ttl=4h

# Get RoleID and SecretID
ROLE_ID=$(vault read -field=role_id auth/approle/role/librarytech-app/role-id)
SECRET_ID=$(vault write -field=secret_id -f auth/approle/role/librarytech-app/secret-id)

echo ""
echo "=========================================="
echo "Vault inicializado com sucesso!"
echo "=========================================="
echo "VAULT_ADDR: $VAULT_ADDR"
echo "VAULT_TOKEN: $VAULT_TOKEN"
echo ""
echo "AppRole Credentials:"
echo "  ROLE_ID: $ROLE_ID"
echo "  SECRET_ID: $SECRET_ID"
echo ""
echo "Secrets armazenados:"
echo "  - secret/librarytech/database (credenciais DB)"
echo "  - secret/librarytech/flask (secret key)"
echo "  - secret/librarytech/api (API keys)"
echo "=========================================="

# Save credentials to file for application use
cat > /vault/data/approle-credentials.txt << EOF
VAULT_ROLE_ID=$ROLE_ID
VAULT_SECRET_ID=$SECRET_ID
EOF

echo "Credenciais AppRole salvas em /vault/data/approle-credentials.txt"
