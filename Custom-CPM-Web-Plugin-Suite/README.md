# Custom CPM Web Plugin Suite

![C#](https://img.shields.io/badge/C%23-.NET%20Framework%204.8-blue)
![Selenium](https://img.shields.io/badge/Selenium-WebDriver-green)
![CyberArk CPM](https://img.shields.io/badge/CyberArk%20CPM-v12.x%2B-orange)

## Overview

This repository contains a suite of advanced **Custom CPM Plugins** developed for the CyberArk Central Policy Manager. These plugins extend CyberArk's out-of-the-box capabilities to manage credentials for complex web applications that require multi-step authentication, dynamic elements, or non-standard login flows.

The suite includes a robust **Generic Web Plugin Framework** extension that handles common edge cases like "Change Password on Next Logon," CAPTCHA logic (for dev/test environments), and shadow DOM elements.

## Features

- **Dynamic Element Handling**: Uses intelligent waits and XPath strategies to handle slow-loading or dynamic JS applications.
- **Enhanced Error Handling**: Maps specific application error messages (e.g., "Account Locked", "Password Expired") to CyberArk return codes, allowing for automated remediation workflows.
- **Shadow DOM Support**: Includes helper methods to interact with modern web components encapuslated in Shadow DOMs.
- **Multi-Factor Awareness**: Logic to handle specific MFA bypass scenarios for service accounts (where applicable/allowed).

## Plugin Architecture

The plugin is built using the **CyberArk Web Application CPM Plugin Framework** and **Selenium WebDriver**.

### Directory Structure

- `bin/`: Contains the compiled DLLs and third-party drivers (ChromeDriver/GeckoDriver).
- `platforms/`: XML exports of the CyberArk Platform configurations.
- `web_definitions/`: The core logic files (INI) defining the web flow actions.
- `src/`: C# source history for custom extensions (DLLs).

## Configuration: WebFormFields.ini

The heart of the plugin is the `WebFormFields.ini`, which defines the interaction flow using a custom syntax mapped to Selenium actions.

```ini
[Verify]
submit_login_btn > (Click) (SearchBy=Id)
username_input > {Username} (SearchBy=Name)
password_input > {Password} (SearchBy=Name)
login_button > (Click) (SearchBy=XPath)
validate_element > (Validation) (SearchBy=Id) (Exist=True)

[Change]
... (See full file for details)
```

## Prerequisities

- **CyberArk CPM** v11.5 or higher.
- **.NET Framework 4.8** installed on the CPM server.
- **Browser Drivers** (ChromeDriver/EdgeDriver) matching the installed browser version.

## Deployment

1. **Import Platform**:
   Import `platforms/PrivilegedAccount.xml` via the PVWA > Platform Management.

2. **Deploy Binaries**:
   Copy the contents of `bin/` to the CPM's `bin` directory (or a subfolder if using TPC).

3. **Configure Policy**:
   Assign the platform to the target accounts.

## Troubleshooting

- **Debug Mode**: Set `Debug=Yes` in the platform configuration to generate detailed trace logs in the CPM `Log` folder.
- **Screenshot Logging**: The plugin is configured to capture screenshots upon failure, saved to `Log/Screenshots`.

## Disclaimer

This plugin is provided "as-is". Always test custom plugins in a non-production environment before deploying to production.
