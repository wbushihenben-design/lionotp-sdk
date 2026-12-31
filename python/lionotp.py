"""
LionOTP Official Python SDK (Zero external dependencies, Python 3.8+)
Clean Apple iCloud Email OTP & Verification API — https://otp.lionbaobao.com/
Claim 4 FREE trial credits via Telegram: https://t.me/ShibaoShop_bot?start=bonus
"""

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional


class LionOTPError(Exception):
    """Raised when the LionOTP API returns an error response."""


class LionOTPClient:
    def __init__(
        self,
        api_key: str,
        base_url: str = "https://otp.lionbaobao.com",
        timeout: float = 20.0,
    ) -> None:
        if not api_key or not api_key.strip():
            raise ValueError("api_key is required")
        self.api_key = api_key.strip()
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _get(self, path: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        q = {"api_key": self.api_key}
        if params:
            for k, v in params.items():
                if v is not None:
                    q[k] = str(v)
        url = f"{self.base_url}{path}?{urllib.parse.urlencode(q)}"
        req = urllib.request.Request(
            url,
            headers={
                "X-API-Key": self.api_key,
                "User-Agent": "lionotp-python-sdk/1.0",
                "Accept": "application/json",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                raw = resp.read().decode("utf-8")
                data = json.loads(raw)
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")
            raise LionOTPError(f"HTTP {e.code}: {body}") from e
        except Exception as e:
            raise LionOTPError(f"Request failed: {e}") from e

        if isinstance(data, dict) and data.get("status") == "error":
            raise LionOTPError(f"{data.get('error', 'API_ERROR')}: {data.get('message', data)}")
        return data

    def get_balance(self) -> Dict[str, Any]:
        """Returns current account balance and credit summary."""
        return self._get("/api/mail/getBalance")

    def get_price_rests(self) -> Dict[str, Any]:
        """Returns all supported services, credit costs, and live iCloud mailbox stock."""
        return self._get("/api/mail/getPriceRests")

    def get_activation(self, service: str = "openai") -> Dict[str, Any]:
        """Allocates a clean @icloud.com mailbox for the requested service code."""
        return self._get("/api/mail/getActivation", {"service": service})

    def get_code(self, activation_id: str) -> Dict[str, Any]:
        """Fetches the current status, OTP code, and verification link for an activation."""
        return self._get("/api/mail/getCode", {"id": activation_id})

    def cancel_activation(self, activation_id: str) -> Dict[str, Any]:
        """Cancels a waiting activation (status=8) and refunds frozen credits."""
        return self._get("/api/mail/setStatus", {"id": activation_id, "status": 8})

    def wait_for_code(
        self,
        activation_id: str,
        timeout: int = 180,
        poll_interval: float = 3.0,
    ) -> Dict[str, Any]:
        """Polls until an OTP code or verification link arrives, or raises TimeoutError."""
        deadline = time.time() + timeout
        while time.time() < deadline:
            res = self.get_code(activation_id)
            code = res.get("code") or res.get("otp")
            link = res.get("link") or res.get("verify_link")
            status = str(res.get("status", "")).lower()
            if code or link or status in ("ok", "done", "completed", "received"):
                return res
            if status in ("cancelled", "canceled", "expired"):
                raise LionOTPError(f"Activation ended with status: {status}")
            time.sleep(poll_interval)
        raise TimeoutError(f"No OTP received within {timeout}s for activation {activation_id}")
