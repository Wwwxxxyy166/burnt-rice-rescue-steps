import os

# Save the top layer, ditch the char, lose the smell.
ENTRY = """1. Off heat, don't stir: spoon clean top rice into a warm bowl, leaving scorched grains behind.
2. Lay white bread on top, cover 5 minutes to absorb burnt smell, then discard bread.
3. Fluff with a fork, add a squeeze of lemon, serve now; bin the charred bottom."""
LIMIT = 280

assert 1 <= len(ENTRY) <= LIMIT
assert len(ENTRY.splitlines()) == 3

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
