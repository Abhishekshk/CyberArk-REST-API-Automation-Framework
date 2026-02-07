# DevSecOps Pipeline Integration with CyberArk Conjur

![Docker](https://img.shields.io/badge/Container-Docker-blue)
![Jenkins](https://img.shields.io/badge/CI%2FCD-Jenkins-red)
![Conjur](https://img.shields.io/badge/Secrets-CyberArk%20Conjur-green)

## Overview

This project demonstrates a "Shift Left" security approach by integrating **CyberArk Conjur** into a CI/CD pipeline. Instead of storing sensitive credentials (API keys, DB passwords) in source code or CI/CD variables, the application retrieves them dynamically at runtime.

This ensures:
- **Zero Hardcoded Secrets**: Credentials never exist in the codebase.
- **Centralized Audit**: All secret access is logged in CyberArk.
- **Easy Rotation**: Secrets can be rotated in the Vault without breaking the application or pipeline.

## Workflows

### 1. Identity-Based Authentication
Each component (Jenkins, Application) has a unique "Machine Identity" in Conjur.
```mermaid
graph LR
    A[Jenkins Pipeline] -- JWT Auth --> B[Conjur];
    B -- Access Token --> A;
    A -- Retrieve Secret --> B;
```

### 2. Secret Injection
We use the **Conjur Summon** tool to inject secrets as environment variables into the application container process.

## Repository Structure

- `policy/`: YAML Policy definitions for Conjur (Users, Hosts, Layers).
- `pipeline/`: Jenkinsfile demonstrating the secure build and deploy steps.
- `app/`: A sample Python Flask application that requires a database connection.
- `scripts/`: Helper scripts for policy loading and rotation testing.

## Configuration

### Policy (`policy/users.yaml`)
Defines the `host` identity and the `variable` that the host has permission to basic "execution" privileges on.

```yaml
- !host
  id: my-app/backend

- !variable
  id: database/password

- !permit
  role: !host my-app/backend
  privileges: [ read, execute ]
  resource: !variable database/password
```

### Application (`app.py`)
The application code remains clean and unaware of Conjur. It simply expects an environment variable `DB_PASSWORD`.

```python
# Secure: Logic is decoupled from secret storage
db_pass = os.environ.get('DB_PASSWORD')
```

## How to Run

1. **Start Conjur**:
   ```bash
   docker-compose up -d conjur
   ```

2. **Load Policy**:
   ```bash
   conjur policy load -b root -f policy/users.yaml
   ```

3. **Run Pipeline**:
   Trigger the Jenkins job defined in `pipeline/Jenkinsfile`.

## Prerequisites
- Docker & Docker Compose
- CyberArk Conjur Open Source (or Enterprise)
- Jenkins with Conjur Plugin installed.
