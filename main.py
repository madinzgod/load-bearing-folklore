import os

# Load-Bearing Excuse: why the temporary workaround cannot be pulled.
# The excuse an agent actually gives in an incident review: admit the
# patch was temporary, then name everything that quietly built on its
# misbehavior, so removal reads as an outage, not a cleanup. Here the
# duplicate events are no longer a bug anyone sees: billing reads them
# as proof of delivery and alerting reads them as heartbeats, so the
# "fix" is the thing that pages everyone.
text = (
    "That retry loop was temporary in March; since then billing counts "
    "its duplicate events as proof of delivery and alerts read them as "
    "heartbeats, so deleting my workaround is now the outage."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
