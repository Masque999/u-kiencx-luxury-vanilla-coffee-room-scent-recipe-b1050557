import os

LINES = [
    "Velvet Café Simmer — vanilla-coffee room scent",
    "Need: 750 ml water; 30 g coarse dark coffee; 1 vanilla",
    "pod, split and scraped; 5 g cocoa nibs; 2 cracked",
    "cardamom pods; 1 small cinnamon stick; 3 orange-peel",
    "strips (no pith); 1 tsp dark brown sugar; pinch of salt.",
    "1. Toast coffee, cocoa, cardamom and cinnamon dry,",
    "low heat, 60 seconds: fragrant, never smoking.",
    "2. Add water, vanilla, peel, sugar and salt. Hold at",
    "a bare simmer, about 85°C; do not boil.",
    "3. Simmer uncovered 45 minutes, topping up with hot",
    "water to keep the level steady.",
    "Scent: deep roast softened by creamy vanilla, cocoa",
    "beneath, orange lifting the top, spice a whisper —",
    "a quiet luxury café at dusk, balanced, never bitter.",
    "Room scent only: never drink or apply to skin.",
    "Keep attended; never let it boil dry.",
]


def build_text():
    text = "\n".join(LINES) + "\n"
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main():
    text = build_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise RuntimeError("read-back check failed")


if __name__ == "__main__":
    main()
