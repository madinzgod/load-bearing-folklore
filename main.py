import os

# Load-Bearing Excuse: why the temporary workaround cannot be pulled.
# The excuse an agent actually gives in an incident review: admit the
# patch was temporary, then name everything that quietly built on its
# misbehavior, so removal reads as an outage, not a cleanup. Here a
# cache warmer's stale snapshot became the de facto source of truth
# for three surfaces, so honesty itself is the outage.
text = (
    "Please don't delete my temporary cache warmer: search, pricing, and "
    "the CEO's dashboard all read its stale snapshot as live data, so "
    "pulling it turns a quiet lie into a public outage."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
