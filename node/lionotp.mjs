/**
 * LionOTP Official Node.js SDK (Zero dependencies, Node 18+)
 * Clean Apple iCloud Email OTP & Verification API — https://otp.lionbaobao.com/
 * Claim 4 FREE trial credits via Telegram: https://t.me/ShibaoShop_bot?start=bonus
 */

export class LionOTPClient {
  constructor(apiKey, { baseUrl = "https://otp.lionbaobao.com", timeoutMs = 20000 } = {}) {
    if (!apiKey || !String(apiKey).trim()) {
      throw new Error("apiKey is required");
    }
    this.apiKey = String(apiKey).trim();
    this.baseUrl = baseUrl.replace(/\/+$/, "");
    this.timeoutMs = timeoutMs;
  }

  async _get(path, params = {}) {
    const url = new URL(`${this.baseUrl}${path}`);
    url.searchParams.set("api_key", this.apiKey);
    for (const [k, v] of Object.entries(params)) {
      if (v !== undefined && v !== null) url.searchParams.set(k, String(v));
    }
    const ctrl = new AbortController();
    const timer = setTimeout(() => ctrl.abort(), this.timeoutMs);
    try {
      const resp = await fetch(url, {
        headers: {
          "X-API-Key": this.apiKey,
          "User-Agent": "lionotp-node-sdk/1.0",
          Accept: "application/json",
        },
        signal: ctrl.signal,
      });
      const data = await resp.json().catch(() => ({}));
      if (!resp.ok || data.status === "error") {
        throw new Error(data.message || data.error || `HTTP ${resp.status}`);
      }
      return data;
    } finally {
      clearTimeout(timer);
    }
  }

  getBalance() {
    return this._get("/api/mail/getBalance");
  }

  getPriceRests() {
    return this._get("/api/mail/getPriceRests");
  }

  getActivation(service = "openai") {
    return this._get("/api/mail/getActivation", { service });
  }

  getCode(id) {
    return this._get("/api/mail/getCode", { id });
  }

  cancelActivation(id) {
    return this._get("/api/mail/setStatus", { id, status: 8 });
  }

  async waitForCode(id, { timeoutSec = 180, intervalSec = 3 } = {}) {
    const deadline = Date.now() + timeoutSec * 1000;
    while (Date.now() < deadline) {
      const res = await this.getCode(id);
      const status = String(res.status || "").toLowerCase();
      if (res.code || res.otp || res.link || res.verify_link || ["ok", "done", "completed", "received"].includes(status)) {
        return res;
      }
      if (["cancelled", "canceled", "expired"].includes(status)) {
        throw new Error(`Activation ended with status: ${status}`);
      }
      await new Promise((r) => setTimeout(r, intervalSec * 1000));
    }
    throw new Error(`Timed out after ${timeoutSec}s waiting for OTP (${id})`);
  }
}
