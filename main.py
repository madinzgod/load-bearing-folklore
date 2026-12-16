import os

# Load-Bearing Excuse v8: a temporary typo in an error message got
# parsed by billing, written into partner contracts, and adopted by
# support as a status code, so the one-character fix is legally and
# technically a breaking change.
text = (
    "Please don't fix my temporary typo: billing parses that error "
    "text, two partners contractually depend on it, and support reads "
    "it as a status code — correcting one letter breaks production."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
