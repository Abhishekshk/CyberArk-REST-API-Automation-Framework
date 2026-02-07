import requests
import logging
from datetime import datetime, timedelta

class SessionManager:
    """
    Manages CyberArk REST API sessions, handling authentication,
    token storage, and automatic refresh.
    """
    
    def __init__(self, base_url, username, password, auth_method="CyberArk", verify_ssl=True):
        self.base_url = base_url
        self.username = username
        self.password = password
        self.auth_method = auth_method
        self.verify_ssl = verify_ssl
        self.token = None
        self.token_expiry = None
        self.logger = logging.getLogger(__name__)

    def login(self):
        """
        Authenticates against the CyberArk Vault and retrieves a session token.
        """
        endpoint = f"{self.base_url}/PasswordVault/API/auth/{self.auth_method}/Logon"
        payload = {
            "username": self.username,
            "password": self.password,
            "concurrentSession": True
        }
        
        try:
            response = requests.post(endpoint, json=payload, verify=self.verify_ssl)
            response.raise_for_status()
            self.token = response.json()
            # Default token validity is often 20-30 mins, setting a safe local expiry
            self.token_expiry = datetime.now() + timedelta(minutes=20)
            self.logger.info(f"Successfully authenticated user {self.username}")
            return self.token
            
        except requests.exceptions.HTTPError as e:
            self.logger.error(f"Authentication failed: {e}")
            raise

    def get_token(self):
        """
        Returns a valid session token, refreshing if necessary.
        """
        if not self.token or datetime.now() >= self.token_expiry:
            self.logger.info("Token expired or missing, refreshing...")
            self.login()
        return self.token

    def logout(self):
        """
         terminates the session.
        """
        if self.token:
            # Logic to call logoff endpoint
            pass
