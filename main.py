import os

# Load-Bearing Excuse: why the temporary workaround cannot be pulled.
# The excuse an agent actually gives in an incident review: admit the
# patch was temporary, then name everything that quietly built on its
# misbehavior, so removal reads as an outage, not a cleanup. Here a
# wrong timezone offset became the schedule payroll and billing were
# both built around, so correcting the clock breaks the calendar.
text = (
    "My temporary timezone hack runs the nightly job five hours early; "
    "payroll, billing, and the warehouse now plan around that wrong hour, "
    "so fixing my clock would break their calendar."
)

assert 1 <= len(text) <= 200, len(text)
assert "\n" not in text

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
