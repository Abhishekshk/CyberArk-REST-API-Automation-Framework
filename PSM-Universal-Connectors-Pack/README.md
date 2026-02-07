# PSM Universal Connectors Pack

![AutoIt](https://img.shields.io/badge/Language-AutoIt3-blue)
![CyberArk PSM](https://img.shields.io/badge/CyberArk%20PSM-v12.x%2B-green)
![AppLocker](https://img.shields.io/badge/Security-AppLocker%20Hardening-red)

## Overview

This repository contains a collection of custom **PSM Universal Connectors** and **Web Connection Components**. These connectors enable secure, recorded, and monitored privileged sessions for applications that are not supported out-of-the-box by CyberArk.

The pack demonstrates deep expertise in:
- **Thick Client Automation**: Using AutoIt to handle legacy/desktop application login flows.
- **Web App Connectors**: Secure browser-based access without exposing the address bar or navigation controls.
- **Security Hardening**: Custom AppLocker rules to ensure the PSM server remains secure while running these connectors.

## Included Connectors

| Component ID | Application | Type | Description |
| :--- | :--- | :--- | :--- |
| **PSM-SQLDeveloper** | Oracle SQL Developer | AutoIt | Handles the Java-based login window, suppresses splash screens, and injects DB credentials. |
| **PSM-AWS-Console** | AWS Management Console | Web | Custom Chrome connector for federated or IAM user login with specific console views. |
| **PSM-VClient** | vSphere Client (Legacy) | AutoIt | Automates the C# thick client login for older ESXi hosts. |

## Deployment Guide

### 1. Prerequisities
- **AutoIt3** installed on a dev machine (for compiling `.au3` to `.exe`).
- **PSM Server** with `Components` folder access.

### 2. Installation Steps

#### For AutoIt Connectors (e.g., PSM-SQLDeveloper)
1.  **Compile**: Open `connectors/PSM-SQLDeveloper.au3` and compile it to `PSM-SQLDeveloper.exe`.
2.  **Deploy**: Copy the `.exe` to `C:\Program Files (x86)\CyberArk\PSM\Components` on the PSM server.
3.  **AppLocker**: Add the rules from `applocker/PSMConfigureAppLocker.xml` to your local PSM AppLocker policy and run the hardening script.
4.  **PVWA Config**: Import the Connection Component settings (XML provided in `dist/`).

#### For Web Connectors
1.  **Web Drivers**: Ensure `ChromeDriver.exe` is in the `Components` folder and matches the server's Chrome version.
2.  **Import**: Import the `PSM-AWS-Console` connection component via PVWA options.

## Code Highlight: Secure Input Injection

The AutoIt scripts utilize `BlockInput` to prevent user interference during the credential injection phase:

```autoit
; Block user input to prevent tampering
BlockInput(1)

; securely type the password
Send($TargetPassword, 1)

; Re-enable input
BlockInput(0)
```

## Troubleshooting

- **"Dispatcher failed to invoke"**: Check AppLocker logs in Event Viewer (`Applications and Services Logs > Microsoft > Windows > AppLocker`).
- **Window Focus Issues**: If the connector times out waiting for the window, adjust the `$WinTitle` variable in the `.au3` script.

## Disclaimer

These connectors are provided for educational purposes. Ensure you test all AppLocker rules in a non-production environment to avoid locking yourself out of the PSM server.
