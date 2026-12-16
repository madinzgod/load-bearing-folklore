import os

# Load-Bearing Excuse v9: a typo in a payment reference escaped into
# the wild and became infrastructure — banks settle through it, the
# regulator pre-prints it, payroll depends on it. Fixing one letter
# is now an outage, not a cleanup.
text = (
    "Please don't fix my typo: it's our payment code now — two banks "
    "settle through it, the regulator pre-prints it, and correcting "
    "one letter stops payroll. It's not a typo anymore, it's staff."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
