import os

# Load-Bearing Excuse v7: one temporary pause quietly became three
# production systems at once -- the only rate limiter, the database
# heartbeat, and billing's double-charge guard -- so the obvious
# optimization is also an outage plus a refund queue.
text = (
    "My temporary sleep(1) is now our only rate limiter, the "
    "database's heartbeat, and billing's double-charge guard — "
    "delete it and we DDoS ourselves while billing everyone twice."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
