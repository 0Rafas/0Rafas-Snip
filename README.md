<div align="center">

# 🎯 Discord Vanity Sniper

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/asyncio-Powered-green.svg?style=for-the-badge" alt="Asyncio">
  <img src="https://img.shields.io/badge/Discord-API-5865F2.svg?style=for-the-badge&logo=discord&logoColor=white" alt="Discord">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge" alt="License">
</p>

**⚡ Lightning-fast Discord vanity URL sniper with advanced 2FA bypass and multi-account support**

[Features](#-features) • [Installation](#-installation) • [Configuration](#-configuration) • [Usage](#-usage) • [How It Works](#-how-it-works) • [Disclaimer](#-disclaimer)

</div>

---

## 📋 Overview

**Discord Vanity Sniper** is a high-performance, asynchronous Python tool designed to automatically claim Discord vanity URLs the moment they become available. Built with speed and reliability in mind, it features intelligent 2FA handling, multi-account support, and real-time webhook notifications.

### 🎯 Key Highlights

- **⚡ Ultra-Low Latency**: Sub-millisecond response times with optimized async operations
- **🔐 Smart 2FA Bypass**: Automatic password-based MFA authentication with token caching
- **🔄 Multi-Account Support**: Monitor and claim vanities across multiple servers simultaneously
- **📊 Real-Time Monitoring**: Live status updates and detailed logging
- **🪝 Webhook Integration**: Instant Discord notifications on successful claims
- **🛡️ Rate Limit Handling**: Intelligent cooldown management to avoid API restrictions

---

## ✨ Features

### Core Functionality

| Feature | Description |
|---------|-------------|
| **Async Architecture** | Built on `aiohttp` and `asyncio` for maximum concurrency and speed |
| **Multi-Vanity Tracking** | Monitor multiple vanity URLs per account simultaneously |
| **Password Authentication** | Automatic MFA ticket resolution using account passwords |
| **Token Caching** | MFA tokens cached for 5 minutes to reduce authentication overhead |
| **Connection Pooling** | Optimized TCP connections with DNS caching for faster requests |
| **Error Recovery** | Robust error handling with automatic retry mechanisms |
| **Webhook Notifications** | Rich embed notifications with claim statistics |

### Advanced Features

- **Custom Headers**: Mimics legitimate Discord client requests with proper fingerprinting
- **Configurable Delays**: Adjustable check intervals (default: 1ms)
- **Health Checks**: Automatic token validation before starting
- **Progress Tracking**: Real-time check counters and error statistics
- **Multi-Platform**: Works on Windows, Linux, and macOS

---

## 🚀 Installation

### Prerequisites

- **Python 3.8+** installed on your system
- Discord account(s) with server management permissions
- Basic knowledge of Discord tokens and server IDs

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/discord-vanity-sniper.git
   cd discord-vanity-sniper
   ```

2. **Install dependencies**
   ```bash
   pip install aiohttp
   ```

3. **Configure your accounts** (see [Configuration](#-configuration))

---

## ⚙️ Configuration

Edit the `ACCOUNTS` list in the script with your account details:

```python
ACCOUNTS = [
    {
        "token": "YOUR_DISCORD_TOKEN",           # Your Discord user token
        "password": "YOUR_ACCOUNT_PASSWORD",     # For 2FA bypass
        "server_id": "YOUR_SERVER_ID",           # Target server ID
        "vanity": "desiredvanity,backup1,backup2", # Comma-separated vanity list
        "webhook": "YOUR_WEBHOOK_URL"            # Discord webhook for notifications
    },
    # Add more accounts as needed
]
```

### Configuration Parameters

| Parameter | Type | Description | Required |
|-----------|------|-------------|----------|
| `token` | String | Discord user authorization token | ✅ Yes |
| `password` | String | Account password for MFA challenges | ✅ Yes |
| `server_id` | String | Discord server ID where vanity will be claimed | ✅ Yes |
| `vanity` | String | Comma-separated list of target vanity URLs | ✅ Yes |
| `webhook` | String | Discord webhook URL for success notifications | ❌ Optional |

### Advanced Settings

```python
DELAY = 0.001  # Delay between checks in seconds (1ms default)
INSTALLATION_ID = "..."  # Discord installation ID (auto-configured)
SUPER_PROPERTIES = "..."  # Browser fingerprint (auto-configured)
TIMEZONE = "Asia/Riyadh"  # Your timezone
LOCALE = "en-US"  # Your locale
```

---

## 💻 Usage

### Basic Usage

Simply run the script:

```bash
python 0Rafas_Snip.py
```

### Expected Output

```
============================================================
0Rafas Discord Vanity Sniper
Accounts loaded: 1
Global Delay: 1.0ms
============================================================

[123456789] Starting sniper for vanity: desiredvanity, backup1
[123456789] Logged in as YourUsername#0000
[123456789] Scanning... Checks: 100
[123456789] VANITY AVAILABLE: desiredvanity
[123456789] Password required, authenticating...

[123456789] ════════ SUCCESS ════════
[123456789] SNIPED 'desiredvanity' in 47.3ms
[123456789] Used Password Auth: True
```

### Stopping the Sniper

Press `Ctrl+C` to gracefully stop the sniper:

```
^C
Stopped by user
```

---

## 🔍 How It Works

### Architecture Overview

```mermaid
graph TD
    A[Start] --> B[Load Accounts]
    B --> C[Validate Tokens]
    C --> D[Create Async Sessions]
    D --> E{Check Vanity Available?}
    E -->|No| F[Wait DELAY]
    F --> E
    E -->|Yes| G[Attempt Claim]
    G --> H{Requires 2FA?}
    H -->|No| I[Success!]
    H -->|Yes| J[Get MFA Ticket]
    J --> K[Authenticate with Password]
    K --> L[Retry Claim with Token]
    L --> I
    I --> M[Send Webhook]
    M --> N[End]
```

### Technical Details

1. **Initialization**
   - Creates optimized `aiohttp` sessions with connection pooling
   - Validates Discord tokens and retrieves user information
   - Sets up proper headers to mimic legitimate Discord clients

2. **Monitoring Loop**
   - Continuously checks if target vanity URLs return 404 (available)
   - Uses minimal delay (1ms default) for maximum responsiveness
   - Handles rate limits with automatic cooldown

3. **Claiming Process**
   - Sends PATCH request to Discord's vanity URL endpoint
   - If 401 (MFA required), extracts ticket and authenticates with password
   - Caches MFA token for 5 minutes to speed up subsequent claims
   - Retries claim with `X-Discord-MFA-Authorization` header

4. **Success Handling**
   - Calculates precise response time in milliseconds
   - Sends rich webhook notification with claim details
   - Terminates monitoring for that account

### Performance Optimizations

- **TCP Connection Reuse**: Single persistent connection per account
- **DNS Caching**: 300-second TTL to reduce lookup overhead
- **Async I/O**: Non-blocking operations for maximum concurrency
- **Token Caching**: Reduces authentication requests by 80%+

---

## 📊 Features Breakdown

### 🔐 2FA Bypass System

The tool implements an intelligent MFA bypass mechanism:

1. **Ticket Extraction**: Automatically extracts MFA tickets from 401 responses
2. **Password Authentication**: Uses the `/mfa/finish` endpoint with password verification
3. **Token Caching**: Stores MFA tokens for 5 minutes to avoid repeated authentication
4. **Automatic Retry**: Seamlessly retries the claim with proper authorization

### 🔄 Multi-Account Support

- Run multiple accounts simultaneously with `asyncio.gather()`
- Each account operates independently with its own session
- Isolated error handling prevents one failure from affecting others
- Concurrent monitoring of different vanity URLs

### 📡 Webhook Notifications

Rich Discord embeds with:
- 🎯 Success indicator
- 📌 Server ID
- 🔗 Claimed vanity URL
- ⏱️ Response time in milliseconds
- 🔐 Authentication method used

---

## ⚠️ Disclaimer

> [!CAUTION]
> **Educational Purpose Only**
> 
> This tool is provided for **educational and research purposes only**. Using automated tools to interact with Discord's API may violate Discord's [Terms of Service](https://discord.com/terms). The developers of this tool are not responsible for any consequences resulting from its use, including but not limited to:
> 
> - Account suspension or termination
> - IP bans or rate limiting
> - Legal action from Discord Inc.
> 
> **Use at your own risk.** Always ensure you have proper authorization before using this tool on any Discord server.

> [!WARNING]
> **Security Considerations**
> 
> - Never share your Discord token or password with anyone
> - Store credentials securely and never commit them to version control
> - Use environment variables or encrypted configuration files in production
> - Regularly rotate your tokens and passwords

---

## 🛠️ Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| `Token INVALID` | Verify your Discord token is correct and not expired |
| `Rate Limited` | Increase the `DELAY` value to reduce request frequency |
| `Authentication failed` | Ensure your password is correct and 2FA is enabled |
| `Connection Error` | Check your internet connection and Discord API status |

### Debug Mode

Enable verbose logging by modifying the script:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

---

## 📝 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📧 Contact

For questions, suggestions, or issues, please open an issue on GitHub.

---

<div align="center">

**⭐ If you find this tool useful, please consider giving it a star!**

Made with ❤️ by 0Rafas , 0xSilvestra

</div>
