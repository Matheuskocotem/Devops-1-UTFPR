"""
Integration with HashiCorp Vault for secrets management
"""
import os
import hvac
import logging

logger = logging.getLogger(__name__)


class VaultClient:
    """HashiCorp Vault client for secret management"""
    
    def __init__(self):
        self.vault_addr = os.getenv('VAULT_ADDR', 'http://vault:8200')
        self.vault_token = os.getenv('VAULT_TOKEN')
        self.client = None
        
        if self.vault_token:
            try:
                self.client = hvac.Client(url=self.vault_addr, token=self.vault_token)
                if self.client.is_authenticated():
                    logger.info("Successfully authenticated with Vault")
                else:
                    logger.warning("Vault authentication failed")
            except Exception as e:
                logger.error(f"Error connecting to Vault: {e}")
    
    def get_secret(self, path: str, key: str = None):
        """
        Retrieve a secret from Vault
        
        Args:
            path: Secret path (e.g., 'librarytech/database')
            key: Specific key to retrieve (optional)
        
        Returns:
            Secret value or None if not found
        """
        if not self.client or not self.client.is_authenticated():
            logger.warning("Vault client not available, using environment variables")
            return None
        
        try:
            secret = self.client.secrets.kv.v2.read_secret_version(path=path)
            data = secret['data']['data']
            
            if key:
                return data.get(key)
            return data
        except Exception as e:
            logger.error(f"Error retrieving secret from Vault: {e}")
            return None
    
    def get_database_config(self):
        """Get database configuration from Vault"""
        db_config = self.get_secret('librarytech/database')
        
        if db_config:
            return {
                'username': db_config.get('username'),
                'password': db_config.get('password'),
                'host': db_config.get('host'),
                'port': db_config.get('port'),
                'database': db_config.get('database')
            }
        
        # Fallback to environment variables
        return {
            'username': os.getenv('DB_USER', 'librarytech'),
            'password': os.getenv('DB_PASSWORD', 'librarytech123'),
            'host': os.getenv('DB_HOST', 'postgres'),
            'port': os.getenv('DB_PORT', '5432'),
            'database': os.getenv('DB_NAME', 'librarytech_db')
        }
    
    def get_flask_secret_key(self):
        """Get Flask secret key from Vault"""
        secret_key = self.get_secret('librarytech/flask', 'secret_key')
        
        if secret_key:
            return secret_key
        
        # Fallback
        return os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')


# Global Vault client instance
vault_client = VaultClient()
