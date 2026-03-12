#!/bin/bash
# Script para gerar certificado SSL auto-assinado para desenvolvimento

CERT_DIR="./ssl_certs"
DOMAIN="bibliotech.com.br"

mkdir -p $CERT_DIR

echo "Gerando certificado SSL auto-assinado para $DOMAIN..."

openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
    -keyout $CERT_DIR/bibliotech.key \
    -out $CERT_DIR/bibliotech.crt \
    -subj "/C=BR/ST=SaoPaulo/L=SaoPaulo/O=LibraryTech Solutions/OU=IT/CN=$DOMAIN/emailAddress=admin@bibliotech.com.br" \
    -addext "subjectAltName=DNS:$DOMAIN,DNS:www.$DOMAIN,DNS:*.bibliotech.com.br"

chmod 644 $CERT_DIR/bibliotech.crt
chmod 600 $CERT_DIR/bibliotech.key

echo "Certificado gerado com sucesso em $CERT_DIR/"
echo "  - Certificado: bibliotech.crt"
echo "  - Chave privada: bibliotech.key"
echo ""
echo "ATENÇÃO: Este é um certificado auto-assinado para desenvolvimento."
echo "Para produção, use certificados de uma CA confiável (Let's Encrypt, etc.)"
