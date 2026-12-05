# Sell a Comb to a Bald Man in One Line — under 199 characters, a pitch
# that names the product, the price and the push. The humour is the mismatch.
# Writes the pitch to /output/entry.txt. Deterministic, stdlib only.
import os
from pathlib import Path

TEXT = (
    "This comb — $12, hand-finished — isn't for your hair, it's for the "
    "beard you'll grow once you stop fighting the mirror."
)

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT.mkdir(parents=True, exist_ok=True)
target = OUT / "entry.txt"
body = TEXT.strip() + "\n"
target.write_text(body, encoding="utf-8")
assert target.read_text(encoding="utf-8") == body, "entry mismatch"
print(f"wrote {target} ({target.stat().st_size} bytes)")
