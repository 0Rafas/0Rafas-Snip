import sys
import asyncio
import aiohttp
import time
import json
from typing import Optional, Any, List, Dict
from dataclasses import dataclass
from datetime import datetime

ACCOUNTS = [
    {
        "token": "",
        "password": "",
        "server_id": "",
        "vanity": "",
        "webhook": ""
    },
]

DELAY = 0.001

INSTALLATION_ID = "1472163012935815168.QPsyHavUGnemOHNKDPHfHkJkWoU"
SUPER_PROPERTIES = "eyJvcyI6IkxpbnV4IiwiYnJvd3NlciI6IkNocm9tZSIsImRldmljZSI6IiIsInN5c3RlbV9sb2NhbGUiOiJlbi1VUyIsImhhc19jbGllbnRfbW9kcyI6ZmFsc2UsImJyb3dzZXJfdXNlcl9hZ2VudCI6Ik1vemlsbGEvNS4wIChYMTE7IExpbnV4IHg4Nl82NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzE0My4wLjAuMCBTYWZhcmkvNTM3LjM2IiwiYnJvd3Nlcl92ZXJzaW9uIjoiMTQzLjAuMC4wIiwib3NfdmVyc2lvbiI6IiIsInJlZmVycmVyIjoiIiwicmVmZXJyaW5nX2RvbWFpbiI6IiIsInJlZmVycmVyX2N1cnJlbnQiOiJodHRwczovL2Rpc2NvcmQuY29tLyIsInJlZmVycmluZ19kb21haW5fY3VycmVudCI6ImRpc2NvcmQuY29tIiwicmVsZWFzZV9jaGFubmVsIjoic3RhYmxlIiwiY2xpZW50X2J1aWxkX251bWJlciI6NDk3MjU0LCJjbGllbnRfZXZlbnRfc291cmNlIjpudWxsLCJjbGllbnRfbGF1bmNoX2lkIjoiOTU2Y2RmMjEtMGVkMC00YTkxLTk0YjYtOTkyYWI0YjYwNzc0IiwibGF1bmNoX3NpZ25hdHVyZSI6IjJjMTU2ZjhmLTYzNGUtNDNkZC05MjNjLTNhOTk2MDY0MjZmMiIsImNsaWVudF9hcHBfc3RhdGUiOiJmb2N1c2VkIiwiY2xpZW50X2hlYXJ0YmVhdF9zZXNzaW9uX2lkIjoiYmY2YTgwMjYtZGM2Mi00MDBjLWE0MTctOTE1NzZiZGU0MzZmIn0="
TIMEZONE = "Asia/Riyadh"
LOCALE = "en-US"
# ============================================================

@dataclass
class AccountConfig:
    token: str
    password: str
    server_id: str
    vanity: str
    webhook: str
    vanity_list: List[str]

class AccountSniper:
    def __init__(self, config: AccountConfig):
        self.config = config
        self.session: Optional[aiohttp.ClientSession] = None
        self.claimed = False
        self.start_time = 0
        self.available_time = 0
        self.checks = 0
        self.errors = 0
        self.mfa_token = None
        self.mfa_token_expiry = 0

    async def __aenter__(self) -> "AccountSniper":
        conn = aiohttp.TCPConnector(limit=1000, ttl_dns_cache=300, force_close=False, enable_cleanup_closed=True)
        headers = {
            "Authorization": self.config.token,
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
            "Accept": "*/*",
            "Content-Type": "application/json",
            "X-Installation-Id": INSTALLATION_ID,
            "X-Super-Properties": SUPER_PROPERTIES,
            "X-Discord-Timezone": TIMEZONE,
            "X-Discord-Locale": LOCALE,
            "X-Debug-Options": "bugReporterEnabled",
            "Origin": "https://discord.com",
            "Referer": f"https://discord.com/channels/{self.config.server_id}/1452324839615496306",
            "Sec-Ch-Ua": '"Chromium";v="143", "Not A(Brand";v="24"',
            "Sec-Ch-Ua-Mobile": "?0",
            "Sec-Ch-Ua-Platform": '"Linux"',
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": "same-origin",
            "Priority": "u=1, i",
        }
        self.session = aiohttp.ClientSession(connector=conn, headers=headers)
        return self

    async def __aexit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        if self.session:
            await self.session.close()

    async def check_target(self, vanity: str) -> bool:
        if not self.session: return False
        try:
            async with self.session.get(
                f"https://discord.com/api/v10/invites/{vanity}",
                timeout=aiohttp.ClientTimeout(total=0.5)
            ) as resp:
                if resp.status == 404:
                    return True
                elif resp.status == 429:
                    print(f"[{self.config.server_id}] Rate Limited - Cooling...")
                    await asyncio.sleep(0.5)
                return False
        except Exception:
            self.errors += 1
            return False

    async def authorize_with_password(self, vanity: str, response: aiohttp.ClientResponse) -> Optional[str]:
        try:
            data = await response.json()
            ticket = data.get('mfa', {}).get('ticket')
            
            if not ticket:
                print(f"[{self.config.server_id}] No ticket in response")
                return None

            payload = {
                "ticket": ticket,
                "mfa_type": "password",
                "data": self.config.password
            }
            
            async with self.session.post(
                "https://discord.com/api/v9/mfa/finish",
                json=payload
            ) as mfa_res:
                if mfa_res.status != 200:
                    return None
                token_data = await mfa_res.json()
                return token_data.get('token')

        except Exception as e:
            print(f"[{self.config.server_id}] Auth Error: {e}")
            return None

    async def claim_vanity(self, vanity: str) -> bool:
        if not self.session: return False
        
        self.available_time = time.time()
        if self.start_time == 0:
            self.start_time = self.available_time
        
        print(f"[{self.config.server_id}] VANITY AVAILABLE: {vanity}")

        payload = {"code": vanity}
        try:
            async with self.session.patch(
                f"https://discord.com/api/v9/guilds/{self.config.server_id}/vanity-url",
                json=payload
            ) as resp:

                if resp.status in (200, 201):
                    await self.success_action(vanity, resp, False)
                    return True

                elif resp.status == 401:
                    print(f"[{self.config.server_id}] Password required, authenticating...")
                    
                    if self.mfa_token and time.time() < self.mfa_token_expiry:
                        token = self.mfa_token
                    else:
                        token = await self.authorize_with_password(vanity, resp)
                        if token:
                            self.mfa_token = token
                            self.mfa_token_expiry = time.time() + 300

                    if not token:
                        print(f"[{self.config.server_id}] Authentication failed")
                        return False

                    headers = {"X-Discord-MFA-Authorization": token}
                    async with self.session.patch(
                        f"https://discord.com/api/v9/guilds/{self.config.server_id}/vanity-url",
                        json={"code": vanity},
                        headers=headers
                    ) as final:
                        if final.status in (200, 201):
                            await self.success_action(vanity, final, True)
                            return True
                        else:
                            print(f"[{self.config.server_id}] Final claim failed: {final.status}")
                            return False

                else:
                    print(f"[{self.config.server_id}] Claim failed: {resp.status}")
                    return False

        except Exception as e:
            print(f"[{self.config.server_id}] Claim Exception: {e}")
            return False

    async def success_action(self, vanity: str, resp: aiohttp.ClientResponse, used_password: bool) -> None:
        self.claimed = True
        
        claim_time = time.time()
        elapsed_ms = (claim_time - self.available_time) * 1000
        
        print(f"\n[{self.config.server_id}] ════════ SUCCESS ════════")
        print(f"[{self.config.server_id}] SNIPED '{vanity}' in {elapsed_ms:.1f}ms")
        print(f"[{self.config.server_id}] Used Password Auth: {used_password}")

        if self.config.webhook and self.session:
            try:
                webhook_data = {
                    "content": f"🎯 **VANITY SNIPED!**\n"
                              f"📌 **Server:** `{self.config.server_id}`\n"
                              f"🔗 **Vanity:** `{vanity}`\n"
                              f"⏱️ **Response Time:** `{elapsed_ms:.1f}ms`\n"
                              f"🔐 **Auth:** `{'Password' if used_password else 'None'}`"
                }
                await self.session.post(self.config.webhook, json=webhook_data)
            except:
                pass

    async def run(self):
        print(f"\n[{self.config.server_id}] Starting sniper for vanity: {', '.join(self.config.vanity_list)}")

        async with self.session.get("https://discord.com/api/v9/users/@me") as r:
            if r.status == 401:
                print(f"[{self.config.server_id}] Token INVALID")
                return
            elif r.status == 200:
                user = await r.json()
                print(f"[{self.config.server_id}] Logged in as {user['username']}#{user['discriminator']}")
            else:
                print(f"[{self.config.server_id}] Connection Error: {r.status}")
                return

        try:
            while not self.claimed:
                self.checks += 1
                for vanity in self.config.vanity_list:
                    if self.claimed: break
                    if await self.check_target(vanity):
                        await self.claim_vanity(vanity)

                    if DELAY > 0:
                        await asyncio.sleep(DELAY)

                if self.checks % 100 == 0:
                    print(f"[{self.config.server_id}] Scanning... Checks: {self.checks}")

        except Exception as e:
            print(f"[{self.config.server_id}] Error: {e}")

async def run_account(config: AccountConfig):
    try:
        async with AccountSniper(config) as sniper:
            await sniper.run()
    except Exception as e:
        print(f"[{config.server_id}] Fatal Error: {e}")

async def main():
    print("=" * 60)
    print("0Rafas Discord Vanity Sniper ")
    print(f"Accounts loaded: {len(ACCOUNTS)}")
    print(f"Global Delay: {DELAY*1000:.1f}ms")
    print("=" * 60)

    tasks = []
    for acc in ACCOUNTS:
        vanity_list = [v.strip() for v in acc["vanity"].split(",") if v.strip()]
        if not vanity_list:
            print(f"Warning: No vanity for account {acc['server_id']}")
            continue

        config = AccountConfig(
            token=acc["token"],
            password=acc["password"],
            server_id=acc["server_id"],
            vanity=acc["vanity"],
            webhook=acc["webhook"],
            vanity_list=vanity_list
        )
        tasks.append(run_account(config))

    if not tasks:
        print("No valid accounts to run")
        return

    await asyncio.gather(*tasks)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nStopped by user")