import os
import sys
from lionotp import LionOTPClient


def main() -> None:
    api_key = os.environ.get("LIONOTP_API_KEY", "").strip()
    if not api_key:
        print("Set LIONOTP_API_KEY first (get 4 FREE credits at https://t.me/ShibaoShop_bot?start=bonus)")
        sys.exit(1)

    service = sys.argv[1] if len(sys.argv) > 1 else "openai"
    client = LionOTPClient(api_key=api_key)

    print("1. Balance:", client.get_balance())
    act = client.get_activation(service=service)
    print(f"2. Allocated clean iCloud email: {act.get('email')} (id={act.get('id')})")
    print("3. Waiting for OTP email...")

    try:
        res = client.wait_for_code(act["id"], timeout=180, poll_interval=3)
        print("4. Received!", "Code:", res.get("code"), "Link:", res.get("link"))
    except TimeoutError:
        print("Timed out waiting for email — cancelling activation for automatic refund...")
        client.cancel_activation(act["id"])


if __name__ == "__main__":
    main()
