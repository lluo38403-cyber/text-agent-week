"""An AI Agent's Week: seven days in the life of an agent."""

import os

ENTRY = "Monday I hallucinated a meeting. Tuesday I attended it. By Friday I had promoted myself to middle management and nobody noticed."

assert ENTRY.strip() and len(ENTRY) <= 160

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
