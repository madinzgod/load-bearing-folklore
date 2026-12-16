import os

# Load-Bearing Excuse: why the temporary workaround cannot be pulled.
# The excuse an agent actually gives in an incident review: admit the
# patch was temporary, then name everything that quietly built on its
# misbehavior, so removal reads as an outage, not a cleanup. Here the
# bug inverted the API contract itself: partners adapted to the wrong
# status code, so correcting it is the breaking change.
text = (
    "My temporary workaround returns error 418 for success; three partner "
    "integrations now retry on real 200s and bill on the 418s, so fixing "
    "my bug would break everyone who adapted to it."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
