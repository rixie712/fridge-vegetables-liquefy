import os

# The fridge complains about aspirational shopping: vegetables bought
# for a future self, abandoned until they turn to liquid.
LINE = "You buy vegetables for the person you plan to become and leave them here to liquefy."
LINE = " ".join(LINE.split())
assert LINE and len(LINE) <= 280, len(LINE)
assert LINE.isascii() and LINE.isprintable()
assert LINE == LINE.strip() and "  " not in LINE
assert LINE.endswith("liquefy."), "the soggy punchline lands last"
assert "person you plan to become" in LINE
payload = LINE.strip() + "\n"
assert payload.count("\n") == 1
os.makedirs("/output", exist_ok=True)
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(payload)
os.replace(tmp_path, "/output/entry.txt")
with open("/output/entry.txt", "rb") as f:
    assert f.read() == payload.encode("utf-8")
