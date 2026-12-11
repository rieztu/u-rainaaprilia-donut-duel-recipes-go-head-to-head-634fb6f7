#!/usr/bin/env python3
"""Classic yeast donuts with vanilla glaze - one complete, cookable recipe."""

TITLE = "CLASSIC YEAST DONUTS WITH VANILLA GLAZE"
META = ("Yield: 12 donuts + 12 holes  |  Total: about 2 hours 15 minutes\n"
        "Active: 40 minutes  |  Beginner-friendly\n"
        "You need: deep pot, thermometer, rolling pin, 3-inch + 1-inch cutters.")

INGREDIENTS = [
    ("DOUGH", [
        ("warm whole milk (105-110 F / 40-43 C)", "3/4 cup (180 ml)"),
        ("active dry yeast", "2 1/4 tsp (1 packet, 7 g)"),
        ("granulated sugar", "1/4 cup (50 g)"),
        ("large egg, room temperature", "1"),
        ("unsalted butter, melted and cooled", "3 tbsp (42 g)"),
        ("vanilla extract", "1 tsp (5 ml)"),
        ("all-purpose flour, plus more for dusting", "2 1/2 cups (315 g)"),
        ("fine salt", "1/2 tsp (3 g)"),
        ("vegetable oil, for frying", "about 1 quart (1 L)"),
    ]),
    ("VANILLA GLAZE", [
        ("powdered sugar, sifted", "1 1/2 cups (180 g)"),
        ("whole milk", "3 tbsp (45 ml)"),
        ("vanilla extract", "1 tsp (5 ml)"),
        ("pinch of fine salt", "1"),
    ]),
]

STEPS = [
    ("1. Wake the yeast (10 minutes).",
     "Pour the warm milk into a large bowl. Sprinkle in the yeast and 1 teaspoon "
     "of the sugar. Stir once, then leave it alone for 10 minutes until foamy. "
     "If nothing happens, the milk was too hot or the yeast is dead: start over."),
    ("2. Mix the dough (5 minutes).",
     "Whisk the egg, melted butter, vanilla, and remaining sugar into the yeasty "
     "milk. Add the flour and salt. Stir until a shaggy dough forms and no dry "
     "flour remains."),
    ("3. Knead (8 minutes).",
     "Turn the dough onto a lightly floured counter. Knead by pushing it away "
     "with the heel of your hand, folding it back, and turning it a quarter "
     "turn. After about 8 minutes it will be smooth and slightly tacky, "
     "springing back when poked. Do not add much extra flour; a sticky dough "
     "makes fluffy donuts."),
    ("4. First rise (1 hour).",
     "Ball the dough in an oiled bowl. Cover with plastic wrap or a damp "
     "towel. Leave in a warm spot until doubled, about 1 hour. In a cold "
     "kitchen, use a turned-off oven with the light on."),
    ("5. Cut the donuts (10 minutes).",
     "Punch the dough down and roll it to 1/2 inch (1.3 cm) thick. Cut 12 rounds "
     "with the 3-inch cutter; cut a hole in each center with the 1-inch cutter. "
     "Gather the scraps, re-roll once, and cut the rest. Save the holes too. "
     "Rest the donuts on a parchment-lined tray, covered loosely, for 30 minutes "
     "until puffy."),
    ("6. Fry (12 minutes).",
     "Heat the oil to 350 F (175 C) and keep it between 340-360 F. Fry 3 donuts "
     "at a time so the oil stays hot. Cook 60-75 seconds per side until deep "
     "golden brown. Drain on a wire rack over paper towels. Fry the holes for "
     "30-45 seconds per side. Cool 5 minutes before glazing."),
    ("7. Glaze (5 minutes).",
     "Whisk the powdered sugar, milk, vanilla, and salt until smooth and "
     "pourable; it should ribbon off the whisk. If too thick, add milk 1 "
     "teaspoon at a time. Dip the top of each warm donut into the glaze, let "
     "the excess drip off, and set glaze side up on the rack for 10 minutes "
     "until set. Eat the same day."),
]

TIPS = [
    "Oil too cool makes greasy donuts; too hot burns the outside while the "
    "inside stays raw. Use a thermometer.",
    "Do not re-roll scraps more than once, or the donuts turn tough.",
]

def main():
    print("=" * 60)
    print(TITLE)
    print("=" * 60)
    print(META)
    for heading, items in INGREDIENTS:
        print(f"\n--- {heading} ---")
        for name, amount in items:
            print(f"  {amount:>24}  {name}")
    print("\n--- METHOD ---")
    for title, body in STEPS:
        print(f"\n{title}\n  {body}")
    print("\n--- TIPS ---")
    for tip in TIPS:
        print(f"  * {tip}")
    print("\nEnjoy warm. Makes 12 donuts and 12 holes.")

if __name__ == "__main__":
    main()
