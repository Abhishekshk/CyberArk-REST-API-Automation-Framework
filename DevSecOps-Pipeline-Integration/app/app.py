import os
import sys

def connect_database():
    """
    Simulated database connection using environment variables.
    """
    db_user = os.environ.get('DB_USERNAME')
    db_pass = os.environ.get('DB_PASSWORD')

    if not db_pass:
        print("CRITICAL ERROR: DB_PASSWORD environment variable is missing!")
        sys.exit(1)

    print(f"Connecting to database as user '{db_user}'...")
    
    # Simulate authenticating with the password
    # In a real scenario, this would create a connection string
    if len(db_pass) > 8:
        print("Connection Success! Authenticated with secure credential.")
    else:
        print("Connection Failed: Password too weak or invalid.")

if __name__ == "__main__":
    connect_database()
