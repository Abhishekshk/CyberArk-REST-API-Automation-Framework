# CyberArk REST API Automation Framework

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![CyberArk PAS](https://img.shields.io/badge/CyberArk%20PAS-v12.x%2B-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Overview

The **CyberArk REST API Automation Framework** is a modular, enterprise-grade Python solution designed to automate the management of Privileged Access Security (PAS) environments. This framework abstracts the complexity of raw API calls, providing a high-level interface for bulk operations, health monitoring, and compliance reporting.

Designed for scalability, this tool is capable of handling environments with 10k+ accounts, ensuring reliable execution through robust error handling, logging, and session management.

## Key Features

- **Automated Onboarding**: Streamline the creation of Safes, Platforms, and Accounts from CSV/JSON inputs.
- **Intelligent Session Management**: Handles token lifecycle, concurrent sessions, and automatic re-authentication.
- **Health Monitoring**: Proactive checks on PVWA, CPM, and PSM component status depending on API reachability.
- **Stale Account Detection**: Identifies and remediates accounts that haven't been verified or used within policy limits.
- **Compliance Reporting**: Generates detailed JSON/HTML reports on safe permissions and account compliance.

## Architecture

The framework is built on a modular architecture to ensure maintainability and extensibility.

```mermaid
graph TD
    A[Main Controller] --> B[Session Manager];
    A --> C[Module: Onboarding];
    A --> D[Module: Health Check];
    A --> E[Module: Reporting];
    B --> F[CyberArk REST API];
    C --> F;
    D --> F;
    E --> F;
    F --> G[CyberArk Vault];
```

## Prerequisities

- **Python 3.9+**
- **CyberArk PAS Web Services SDK** enabled.
- Types of accounts:
  - **Vault Admin** (for onboarding/safe management)
  - **Auditor** (for reporting modules)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/CyberArk-REST-API-Automation-Framework.git
   cd CyberArk-REST-API-Automation-Framework
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure the environment:
   Edit `config/settings.yaml` with your Vault URL and authentication methods.

## Usage

### Bulk Onboarding

To onboard accounts from a source CSV file:

```bash
python main.py --module onboard --source data/accounts.csv --safe "Target_Safe"
```

### Health Check

To run a system-wide health check and output to console:

```bash
python main.py --module health --format json
```

## Configuration

The `config/settings.yaml` file controls the behavior of the framework.

```yaml
vault:
  url: "https://cyberark.example.com"
  auth_method: "CyberArk" # Options: CyberArk, LDAP, RADIUS
  verify_ssl: true

logging:
  level: "INFO"
  file: "logs/framework.log"

concurrency:
  max_threads: 10
```

## Modules

### Core
- **`session_manager.py`**: Handles authentication and token refresh logic.
- **`api_client.py`**: Wrapper around `requests` for standardizing headers and error handling.

### Functional
- **`onboard_accounts.py`**: Logic for account provisioning.
- **`rotation_logic.py`**: Triggers CPM verification/change actions.
- **`compliance_report.py`**: Generates audit reports.

## Contribution

Contributions are welcome! Please fork the repository and submit a pull request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
