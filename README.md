# ⚡ LionOTP SDK — Clean Apple iCloud Email OTP & Verification API

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](python/)
[![Node.js 18+](https://img.shields.io/badge/node-18+-green.svg)](node/)
[![SMSBower Compatible](https://img.shields.io/badge/API-SMSBower%20Compatible-orange.svg)](https://otp.lionbaobao.com/guides/smsbower-email-otp-api)
[![Telegram Mini App](https://img.shields.io/badge/Telegram-4%20Free%20Trial%20Credits-2AABEE.svg)](https://t.me/ShibaoShop_bot?start=bonus)

Official lightweight **Python** & **Node.js** SDK for **[LionOTP](https://otp.lionbaobao.com/?ref=W9PPP9R4)** — an automated **Apple iCloud (`@icloud.com`) Hide-My-Email** verification & OTP platform with **35,000+ clean mailboxes** replenished hourly across **58+ platforms**.

Stop getting signup-blocked by public disposable / temp-mail domains on **OpenAI / ChatGPT, Claude, Cursor, TikTok, Instagram, Facebook** and other strict platforms.

> 🎁 **Free Trial (No Credit Card):** Claim **4 FREE credits** (2 free email verifications) in 5 seconds via Telegram [@ShibaoShop_bot](https://t.me/ShibaoShop_bot?start=bonus) · Official Channel: [@ShibaoAI](https://t.me/ShibaoAI)

---

## ✨ Why Developers Use LionOTP

- **Clean `@icloud.com` Reputation:** Real Apple iCloud Hide-My-Email addresses instead of blocklisted public temp-mail domains.
- **Massive Live Pool:** `35,000+` active mailboxes (`+1,000+/hr` fresh inventory) isolated per service across `58+` platforms.
- **Drop-In SMSBower-Compatible API:** Works out of the box with standard `getBalance`, `getPriceRests`, `getActivation`, `getCode`, and `setStatus` endpoints.
- **Tiny Cost (~$0.005 / OTP):** Just `2 credits` per verification for OpenAI, TikTok, Instagram, Facebook, and more.
- **Instant Telegram Push & Mini App:** 1-tap zero-password Telegram login, real-time OTP code push notifications, plus shareable read-only inbox links.
- **Self-Service Crypto Top-Up:** Automated `USDT-BEP20 (BSC)` (~$0.03 fee) & `USDT-TRC20` + **+10% referral bonus both ways** on 1st top-up.

---

## 🚀 Quickstart (Get Your API Key in 10 Seconds)

1. Open **[otp.lionbaobao.com](https://otp.lionbaobao.com/?ref=W9PPP9R4)** (or launch the 1-tap Telegram Mini App via **[@ShibaoShop_bot](https://t.me/ShibaoShop_bot?start=bonus)** to get **4 FREE credits**).
2. Copy your `API Key` from the API tab (`otp_...`).
3. Run the Python, Node.js, or cURL example below!

---

## 🐍 Python SDK (Zero Dependencies — Standard Library Only)

```python
from python.lionotp import LionOTPClient

client = LionOTPClient(api_key="YOUR_LIONOTP_API_KEY")

# 1. Check balance & live inventory
print("Balance:", client.get_balance())

# 2. Request a clean @icloud.com mailbox for OpenAI / ChatGPT
act = client.get_activation(service="openai")
print("Activation ID:", act["id"])
print("Use this clean iCloud email:", act["email"])

# 3. Wait automatically for the OTP code & verification link (up to 180s)
result = client.wait_for_code(act["id"], timeout=180, poll_interval=3)
print("OTP Code:", result.get("code"))
print("Verify Link:", result.get("link"))
```

See [`python/example.py`](python/example.py) for a runnable CLI script.

---

## 🟢 Node.js SDK (Zero Dependencies — Built-In `fetch` on Node 18+)

```js
import { LionOTPClient } from "./node/lionotp.mjs";

const client = new LionOTPClient("YOUR_LIONOTP_API_KEY");

// 1. Check balance
console.log("Balance:", await client.getBalance());

// 2. Request a clean @icloud.com mailbox for OpenAI / TikTok / Instagram
const act = await client.getActivation("openai");
console.log("Use this clean iCloud email:", act.email);

// 3. Poll until OTP arrives
const result = await client.waitForCode(act.id, { timeoutSec: 180, intervalSec: 3 });
console.log("OTP Code:", result.code, "Verify Link:", result.link);
```

See [`node/example.mjs`](node/example.mjs) for a full runnable example.

---

## 🔌 Raw REST / cURL Reference (SMSBower-Compatible)

Base URL: `https://otp.lionbaobao.com`  
Auth: Pass `?api_key=YOUR_KEY` query parameter or `X-API-Key: YOUR_KEY` header.

| Endpoint | Description |
|---|---|
| `GET /api/mail/getBalance?api_key=KEY` | Check current credit balance |
| `GET /api/mail/getPriceRests?api_key=KEY` | List all 58+ services, credit costs, and live iCloud mailbox stock |
| `GET /api/mail/getActivation?api_key=KEY&service=openai` | Allocate a fresh `@icloud.com` mailbox for a service |
| `GET /api/mail/getCode?api_key=KEY&id=ACT_ID` | Fetch extracted 6-digit OTP code & verification link |
| `GET /api/mail/setStatus?api_key=KEY&id=ACT_ID&status=8` | Cancel an unused activation (`status=8`) and auto-refund frozen credits |

```bash
# Quick cURL test
curl "https://otp.lionbaobao.com/api/mail/getBalance?api_key=YOUR_KEY"
curl "https://otp.lionbaobao.com/api/mail/getActivation?api_key=YOUR_KEY&service=openai"
curl "https://otp.lionbaobao.com/api/mail/getCode?api_key=YOUR_KEY&id=ACTIVATION_ID"
```

---

## 📚 Guides & Links

- 🌐 **Web Portal:** [https://otp.lionbaobao.com/](https://otp.lionbaobao.com/?ref=W9PPP9R4)
- 🎁 **Claim 4 FREE Credits & Telegram Mini App:** [@ShibaoShop_bot](https://t.me/ShibaoShop_bot?start=bonus)
- 📢 **Official Channel & Live Pool Updates:** [@ShibaoAI](https://t.me/ShibaoAI)
- 📖 **Guides:**
  - [Clean iCloud Email Verification for OpenAI, ChatGPT, Claude & Cursor](https://otp.lionbaobao.com/guides/openai-chatgpt-email-verification)
  - [TikTok, Instagram & Facebook Email OTP Guide](https://otp.lionbaobao.com/guides/tiktok-instagram-email-otp)
  - [SMSBower-Compatible Email OTP API Docs](https://otp.lionbaobao.com/guides/smsbower-email-otp-api)

---

## 📄 License

MIT License — free for personal and commercial automation projects.
