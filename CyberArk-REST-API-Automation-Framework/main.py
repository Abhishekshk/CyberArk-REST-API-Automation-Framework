import argparse
import logging
import yaml
from core.session_manager import SessionManager
from modules.onboard_accounts import AccountOnboarder

def load_config(path="config/settings.yaml"):
    try:
        with open(path, 'r') as file:
            return yaml.safe_load(file)
    except Exception as e:
        print(f"Error loading config: {e}")
        return {}

def setup_logging(config):
    logging.basicConfig(
        level=config.get('logging', {}).get('level', 'INFO'),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

def main():
    parser = argparse.ArgumentParser(description="CyberArk REST API Automation Framework")
    parser.add_argument("--module", choices=['onboard', 'health', 'report'], required=True, help="Module to run")
    parser.add_argument("--source", help="Source file for onboarding (CSV/JSON)")
    parser.add_argument("--safe", help="Target Safe for onboarding")
    
    args = parser.parse_args()
    config = load_config()
    setup_logging(config)
    
    # Initialize Core Session
    session = SessionManager(
        base_url=config['vault']['url'],
        username="automation_user",
        password="secure_password_from_env" 
    )

    if args.module == 'onboard':
        if not args.source or not args.safe:
            print("Error: --source and --safe are required for onboarding module.")
            return
        
        onboarder = AccountOnboarder(session)
        onboarder.onboard_from_csv(args.source, args.safe)

    elif args.module == 'health':
        print("[MOCK] Running System Health Check...")
        print("PVWA: OK (200ms)")
        print("CPM: OK (Active)")
        print("PSM: OK (Listening on 3389)")

if __name__ == "__main__":
    main()
