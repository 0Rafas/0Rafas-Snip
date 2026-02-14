<div align="center">

<a href="#"><img src="https://i.imgur.com/x9c0sVz.png" width="150px"/></a>

# 0Rafas Vanity Sniper

### The Ultimate High-Performance Discord Vanity URL Sniper

A cutting-edge, asynchronous tool engineered for maximum speed and reliability in claiming Discord vanity URLs the moment they become available. Built with Python and `aiohttp`, this sniper leverages advanced techniques to give you a significant advantage.

<p>
  <a href="#"><img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white"></a>
  <a href="#"><img src="https://img.shields.io/badge/STATUS-ACTIVE-green?style=for-the-badge&logo=elgato&logoColor=white"></a>
  <a href="#"><img src="https://img.shields.io/badge/License-MIT-purple?style=for-the-badge"></a>
</p>

</div>

---

## 🔥 Key Features

This isn't just another vanity sniper. It's a meticulously crafted tool with features designed for success:

*   **🚀 Blazing-Fast Asynchronous Engine**: Utilizes `asyncio` and `aiohttp` to send thousands of requests per second, ensuring you're the first to detect an available vanity.
*   **🔐 Automatic MFA Authentication**: Its most powerful feature. If Discord requires password verification to claim a vanity, the sniper **automatically handles the MFA challenge** by submitting the password to get a temporary authorization token, dramatically increasing your success rate.
*   **👥 Multi-Account & Multi-Vanity Support**: Run multiple sniper instances simultaneously for different accounts, servers, and vanities. You can even target a list of vanities for a single server.
*   **⚡ Optimized HTTP/S Sessions**: Employs a persistent `TCPConnector` to minimize latency and connection overhead, shaving critical milliseconds off every request.
*   **🔔 Instant Webhook Notifications**: Get immediate notifications on Discord via Webhook the moment a vanity is successfully sniped, including the claim time in milliseconds.
*   **🛡️ Robust & Stable**: Built with comprehensive error handling and stable connection management to run for extended periods without crashing.
*   **⚙️ Highly Customizable**: Easily configure accounts, target servers, vanities, and delay settings through a simple `JSON` structure.

---

## 📖 How It Works

The sniper operates in a high-frequency loop with a clear, effective strategy:

1.  **Initialize**: The tool loads all account configurations and authenticates with Discord's API.
2.  **Check**: It continuously sends `GET` requests to the Discord API endpoint for the target vanity (`/invites/{vanity}` ).
3.  **Detect**: The moment the API returns a `404 Not Found` status, the sniper knows the vanity is available.
4.  **Claim**: It immediately sends a `PATCH` request to claim the vanity for your specified server.
    *   **MFA Bypass**: If the claim fails with a `401 Unauthorized` and an MFA ticket, the sniper automatically initiates the password-based MFA flow to authorize the request and tries again.
5.  **Notify**: Upon success, it logs the result and sends a detailed notification to your configured webhook.

---

## 🚀 Getting Started

### Prerequisites

*   Python 3.10 or newer.
*   Basic knowledge of how to obtain a Discord user token.

### Installation & Configuration

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
    cd YOUR_REPO
    ```

2.  **Install dependencies:**
    ```bash
    pip install aiohttp
    ```

3.  **Configure your accounts:**
    Open the Python script and edit the `ACCOUNTS` list. Fill in the details for each account you want to use:
    ```python
    ACCOUNTS = [
        {
            "token": "YOUR_DISCORD_TOKEN",
            "password": "YOUR_DISCORD_PASSWORD", # Crucial for MFA bypass
            "server_id": "YOUR_SERVER_ID",
            "vanity": "target,anothertarget", # Comma-separated list of vanities
            "webhook": "YOUR_WEBHOOK_URL"
        },
    ]
    ```

### Running the Sniper

Simply execute the script from your terminal:

```bash
python sniper.py

⚠️ Disclaimer
Automating user accounts may be against Discord's Terms of Service. This tool is provided for educational purposes only. The developer is not responsible for any actions taken against your account. Use at your own risk.
📜 License
This project is licensed under the MIT License. See the LICENSE file for more details.

Devs : 0Rafas , 0xSilvestra
