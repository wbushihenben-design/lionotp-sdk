import { LionOTPClient } from "./lionotp.mjs";

const apiKey = process.env.LIONOTP_API_KEY;
if (!apiKey) {
  console.error("Set LIONOTP_API_KEY first (get 4 FREE credits at https://t.me/ShibaoShop_bot?start=bonus)");
  process.exit(1);
}

const service = process.argv[2] || "openai";
const client = new LionOTPClient(apiKey);

const balance = await client.getBalance();
console.log("1. Balance:", balance);

const act = await client.getActivation(service);
console.log(`2. Allocated clean iCloud email: ${act.email} (id=${act.id})`);

try {
  const res = await client.waitForCode(act.id, { timeoutSec: 180, intervalSec: 3 });
  console.log("3. Received OTP:", res.code, "Link:", res.link);
} catch (err) {
  console.error("Wait failed:", err.message, "— cancelling activation for refund...");
  await client.cancelActivation(act.id).catch(() => {});
}
