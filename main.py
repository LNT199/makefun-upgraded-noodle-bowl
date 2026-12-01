import os

ENTRY = """TOM YUM COCONUT-LIME NOODLES — 1 pack instant noodles (any flavour).
BROTH: 400ml water, 1 tsp tom yum paste, 2 tbsp coconut milk, 1 tsp fish sauce, 1 tsp lime juice, 1/2 tsp sugar.
PROTEIN: 6 peeled prawns.
VEG: 4 tomatoes halved, 50g mushrooms sliced, 1 spring onion sliced.
EGG: 1 egg, boiled 6 min, halved.
TOPPINGS: 1 tsp chilli oil, 1 tbsp crushed peanuts, lime wedge.
COOK: 1. Boil water, egg 6 min, ice bath, peel. 2. Simmer paste, coconut milk, fish sauce, sugar 2 min. 3. Add prawns, tomatoes, mushrooms, 2 min till pink. 4. Noodles 3 min; drain, keep 3 tbsp broth. 5. Bowl noodles, ladle broth, top egg, onion, peanuts, chilli oil, lime.
VARIATIONS: (1) 80g sliced chicken thigh instead of prawns, simmer 4 min. (2) 2 tbsp evaporated milk + extra lime instead of coconut milk, lighter and sharper.
TIPS: (1) Fry paste in 1 tsp oil 30 sec first — it blooms the spice. (2) Lime juice off the heat, so it stays bright. (3) Toss noodles in the kept broth first — flavour without drowning."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"\n[chars: {len(ENTRY)}]")

if __name__ == "__main__":
    main()
