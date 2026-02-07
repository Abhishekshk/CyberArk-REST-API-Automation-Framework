# Intelligent PAM SIEM Handler

![Python](https://img.shields.io/badge/Python-Flask%2FAsyncIO-blue)
![Splunk](https://img.shields.io/badge/Integration-Splunk%2FAzure%20Sentinel-orange)
![CyberArk PTA](https://img.shields.io/badge/Security-Threat%20Analytics-red)

## Overview

This project implements an **Event-Driven Security Response** system for CyberArk. It acts as a middleware that ingests high-fidelity alerts from **CyberArk Privileged Threat Analytics (PTA)** and triggers automated remediation actions or interactive workflows in connection with SIEM/SOAR platforms.

## Use Cases

### 1. Auto-Remediation of Risky Sessions
**Scenario**: PTA detects "Unmanaged Privileged Access" (someone logging into a server directly without PSM).
**Action**: The Handler receives the syslog alert -> calls CyberArk CPM API -> Initiates an immediate password rotation -> Kills the active session.

### 2. Interactive "Dual Control" via Slack
**Scenario**: A user requests access to a highly sensitive safe.
**Action**: Handler detects the request -> Sends an interactive block to the CISO's Slack -> CISO clicks "Approve" -> Handler calls API to grant access.

## Architecture

```mermaid
graph LR
    A[CyberArk System (Vault/PTA)] -- Syslog/SNMP --> B[SIEM / Log Server];
    B -- Webhook --> C[Intelligent Handler (Flask)];
    C -- REST API --> D[CyberArk Vault];
    C -- Webhook --> E[Slack/Teams];
```

## Directory Structure
- `src/listener.py`: Webhook receiver (Flask app) that parses incoming JSON payloads from SIEM/PTA.
- `src/handlers/`: Logic modules for specific threat types (Rotation, Session Termination).
- `config/`: JSON configuration for API endpoints and alerting thresholds.
- `integrations/`: Connectors for Slack, Microsoft Teams, and ServiceNow.

## Configuration (`config/config.json`)

```json
{
  "vault": {
    "url": "https://vault.example.com",
    "verify_ssl": true
  },
  "alerts": {
    "suspected_theft": "rotate_credentials",
    "unmanaged_access": "terminate_session"
  }
}
```

## Running the Service

```bash
# Install dependencies
pip install -r requirements.txt

# Start the listener on port 5000
python src/listener.py
```

## Security Note
This handler has high-privileged access to the Vault (to rotate credentials). Ensure it runs on a hardened server with restricted network access.
