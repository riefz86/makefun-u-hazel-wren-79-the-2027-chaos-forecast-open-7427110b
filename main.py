import os

# 2027 chaos forecast: one photographable scene — grocery prices, a zero
# rate, and a neighbour pawning his second car before dawn.
ENTRY = "In March 2027, eggs hit $14 a dozen, the Fed cuts to zero, and your neighbour queues at 5 a.m. outside a pawn shop to sell his second car."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
