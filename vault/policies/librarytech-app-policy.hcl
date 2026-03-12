# Vault policy for LibraryTech application
# This policy allows the application to read database credentials

path "secret/data/librarytech/database" {
  capabilities = ["read"]
}

path "secret/data/librarytech/flask" {
  capabilities = ["read"]
}

path "secret/metadata/librarytech/*" {
  capabilities = ["list"]
}
