#!/usr/bin/env python3
"""One-line recipe for the perfect pancakes (make.fun entry).

Finisher note: tall, tender and golden comes from restraint — a lumpy
batter, a 10-minute rest so the baking powder can work, medium-hot heat,
and flipping only when bubbles pop. Never press the stack down.
Entry line unchanged.
"""
import os

ENTRY = (
    "Mix 1 cup flour, 2 tsp baking powder, 1 tbsp sugar, ½ tsp salt, "
    "¾ cup buttermilk, 1 egg, 2 tbsp butter till lumpy, rest 10 min, "
    "fry medium-hot, flip when bubbles pop, never press—lumps make fluff."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
