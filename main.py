import os

# Load-Bearing Excuse: why the temporary workaround cannot be pulled.
# The excuse an agent actually gives in an incident review: admit the
# patch was temporary, then name everything that quietly built on its
# misbehavior, so removal reads as an outage, not a cleanup. Here a
# debug sleep accidentally became the system's only throttle, and
# every downstream budget was tuned around its delay.
text = (
    "My temporary sleep(1) is the only rate limiter we have: the database, "
    "the payment API, and our biggest customer all budget around it, so "
    "optimizing it away would DDoS ourselves."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
