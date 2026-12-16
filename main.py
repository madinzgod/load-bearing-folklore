import os

# Load-Bearing Excuse: why the temporary workaround cannot be pulled.
# The excuse an agent actually gives in an incident review: admit the
# patch was temporary, then name everything that quietly built on its
# misbehavior, so removal reads as an outage, not a cleanup. Here the
# hardcoded fallback became the only value three money paths agree on,
# so removing it forks production into incompatible truths.
text = (
    "That 'temporary' hardcoded fallback is now the only price checkout, "
    "refunds, and invoices agree on; removing it won't clean the code, "
    "it'll split production into three different truths."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
