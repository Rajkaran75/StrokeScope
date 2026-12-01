"""Build Lab 01 — Vectors (Applied AI Lab course).

Creates labs/lab-01-vectors.ipynb (nbformat v4).
Run: python3 build_lab01.py
The notebook is designed to run in Google Colab (free, no install) or local Jupyter.
All code cells are executed here first to verify they run cleanly.
"""
import nbformat as nbf
import numpy as np

nb = nbf.v4.new_notebook()
nb.metadata = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.12"},
}
nb.cells = []

def md(source):
    nb.cells.append(nbf.v4.new_markdown_cell(source))

def code(source):
    nb.cells.append(nbf.v4.new_code_cell(source))

# --- Title / intro ---
md("""# Lab 01 — Vectors: The Building Block

**Course:** Applied AI Lab · Year 1, Week 1 (Linear Algebra)
**Pairs with:** Post 2, "AI ਦੀ ਨੀਂਹ : Linear Algebra"
**Run it:** Open this file in [Google Colab](https://colab.research.google.com) (free, runs in your browser, nothing to install) or in Jupyter on your own computer. Run the cells top to bottom: click a cell, press **Shift + Enter**.

**What you will learn**
- What a vector is — a list of numbers — and why AI thinks in vectors.
- The two operations a vector space allows: adding vectors and scaling them.
- The four rules (axioms) that make those operations safe.
- Dimension and basis, using the colours red, green and blue.
- A real transformation: shrinking a photo by scaling its points.

**How this lab works (SANS style)**
- Read the short context first, then run the code.
- Cells marked **✏️ Exercise** are yours to fill in — replace the `...` with your code.
- Run the **Self-check** cell at the end: it tells you if your answers are right.
- Solutions are at the very bottom. Try first, peek only if you are stuck.""")

# --- Setup ---
code("""import numpy as np
print("NumPy version:", np.__version__)""")

# --- Section 1: Why vectors? ---
md("""## 1. Why vectors? (the context first)

A computer only understands numbers. It cannot see a photo, hear a song, or read a word — not directly. So before AI can do anything with the real world, the real world has to be turned into numbers. That is the first job of every AI system, and it is the job vectors do.

A **vector** is just a list of numbers, written in order. That is the whole idea — and it is enough, because almost anything can be turned into a list of numbers:

- A **colour** is 3 numbers: how much red, how much green, how much blue.
- A **photo** is thousands of numbers: the brightness of every pixel.
- A **position** on a screen is 2 numbers: how far across, how far down.
- A **song** is a list of numbers: how loud the sound is at each instant.
- Even a **word** can be a list of numbers (we will get to that in Year 2) — the numbers capture what the word means.

You already think in lists like this, even if you never called them vectors. A shopping list is a list of quantities. A cricket scorecard is a list of runs. A vector is the same idea, made precise: a list of numbers, in a fixed order, that a computer can add, scale and transform.

So before we do any AI, we learn to handle vectors the way a computer does: with code. Everything in this course — photos, colours, positions, and later whole neural networks — is built out of vectors.""")

code("""# A colour is a vector: [red, green, blue]
# Orange = 255 red, 128 green, 0 blue (the same colour from Post 2)
orange = np.array([255, 128, 0])
print("orange =", orange)
print("how many numbers in it:", len(orange))
print("its type:", type(orange))""")

# --- Section 2: The two operations ---
md("""## 2. The two operations

A vector space allows exactly two operations. That is not a limitation — it is the point. These two operations are the *minimum* you need to do algebra, and everything else in linear algebra is built from them.

1. **Vector addition** — add two vectors, number by number. Think of it like combining two shopping lists: the quantities add up, item by item. Geometrically, adding a vector *moves* you: it shifts a point by that much in each direction.
2. **Scalar multiplication** — multiply a vector by a single number (a *scalar*), which stretches or shrinks it. Think of doubling a recipe: every ingredient doubles, the dish stays the same, just bigger. A scalar of 0.5 halves everything; a scalar of 2 doubles it; a negative scalar flips the direction.

Watch what adding colours does: red + green = yellow. That is not a trick — it is how light mixes, and it is the same addition rule working on a real thing.""")

code("""red   = np.array([255, 0, 0])
green = np.array([0, 255, 0])

# 1. Vector addition: add number by number
yellow = red + green
print("red + green =", yellow, " <- yellow!")

# 2. Scalar multiplication: one number stretches the whole vector
half_orange = orange * 0.5
print("orange * 0.5 =", half_orange, " <- darker orange (half as bright)")""")

# --- Section 3: Vector space rules ---
md("""## 3. Vector space — the rules that keep it safe

A **set** is a group of things. A **vector space** is a set of vectors, plus the two operations above, plus four rules (axioms) that keep the operations honest. The rules are the reason you can do algebra with vectors the same way you do it with plain numbers.

Why do the rules matter? Because without them, you could not trust a single calculation. Imagine **closure** failed: you add two vectors and get something that is *not* a vector — now your next step has no meaning, and every result after it is garbage. Or imagine there was no **zero vector**: you could never "do nothing" or "reset", so every calculation would drift. Or no **additive inverse**: you could never subtract, never undo a step, never solve an equation. The axioms are not decoration — they are the guarantee that the arithmetic you already trust for numbers still works when the objects are vectors.

Each rule below is checked with real numbers. If a rule were broken, the `assert` would fail and Python would shout. None of them fail — that is the point.""")

code("""u = np.array([10, 20, 30])
v = np.array([1, 2, 3])
a = 2

# Closure: add or scale, and you stay in the same space (still a 3-number vector)
assert (u + v).shape == (3,), "closure failed: the sum left the space"
assert (a * u).shape == (3,), "closure failed: scaling left the space"

# Zero vector: there is a 0, and adding it changes nothing
zero = np.zeros(3)
assert np.array_equal(u + zero, u), "zero vector failed"

# Additive inverse: every vector has an opposite, and they cancel out
assert np.array_equal(u + (-u), zero), "additive inverse failed"

# Distributivity: scaling a sum = scaling each part, then adding
assert np.array_equal(a * (u + v), a * u + a * v), "distributivity failed"

print("All four rules hold. This is a vector space.")""")

# --- Section 4: Dimension and basis ---
md("""## 4. Dimension and basis

**Basis** is the smallest set of vectors that can build the whole space. Think of it as the *ingredients*: just as every colour in a painting can be mixed from three primary colours, every vector in a space can be built from its basis vectors. **Dimension** is how many vectors are in the basis — how many ingredients you need.

For colours, the basis is red, green and blue — three vectors, so the colour space has dimension 3. Every colour is a combination of those three. The orange from Post 2 is 255 parts red, 128 parts green, 0 parts blue.

One more thing worth knowing: a space can have *different* bases. Printers use CMYK (cyan, magenta, yellow, black) instead of RGB, and that is a different basis for a colour space. The space is the same idea; the basis is a choice of ingredients. We use the standard basis (red, green, blue) because it is the simplest.""")

code("""# The standard basis for colours (R^3)
e_red   = np.array([1, 0, 0])
e_green = np.array([0, 1, 0])
e_blue  = np.array([0, 0, 1])

# Rebuild orange from the basis: 255*red + 128*green + 0*blue
rebuilt = 255 * e_red + 128 * e_green + 0 * e_blue
print("rebuilt =", rebuilt)
print("matches orange:", np.array_equal(rebuilt, orange))
print("dimension of colour space: 3 (red, green, blue)")""")

# --- Section 5: A real transformation ---
md("""## 5. A real transformation — shrink a photo

A photo is a grid of points. Shrinking the photo by half means every point moves to half its position. That is just scalar multiplication: multiply the point by 0.5.

This is not a toy example — it is the single most common thing AI does to images before it processes them. A neural network expects its input at one fixed size, so every photo is resized to that size first. In StrokeScope, the model works on frames resized to 640 pixels wide: every point in the frame is scaled by 640/1920, which is 1/3. The ball at [1216, 497] becomes [405, 166] — the same ball, the same place, in a smaller frame. That is exactly the operation you are about to run.

Take a point at [800, 600] in a photo. Shrink the photo by half. Where does the point go?""")

code("""point = np.array([800, 600])

shrunk = point * 0.5
print("original point:", point)
print("after shrinking by half:", shrunk)
# [400, 300] — the same point, in a photo half the size.
# (Next lab: a matrix does this and more, in one step.)""")

# --- Exercises ---
md("""## ✏️ Exercises — your turn

Replace each `...` with your own code, then run the cell. Do not look at the solutions yet — the Self-check cell below will tell you if you are right.""")

code("""# Exercise 1 — Make a vector for pure blue.
# Pure blue is 0 red, 0 green, 255 blue.
blue = ...  # <-- your code here
print("blue =", blue)""")

code("""# Exercise 2 — What is blue + red? Work it out in code, then read the result.
# (Hint: you already added red + green above and got yellow.)
purple = ...  # <-- your code here
print("blue + red =", purple)""")

code("""# Exercise 3 — A colour photo is 100 pixels wide and 100 pixels tall.
# Each pixel is 3 numbers (R, G, B). How many numbers is the whole photo?
# Compute it in code, not in your head.
width, height, channels = 100, 100, 3
total_numbers = ...  # <-- your code here
print("total numbers in the photo:", total_numbers)""")

code("""# Exercise 4 — Shrink the point [900, 600] to one third of its size.
# (Same idea as the cell above, but the scale is 1/3, not 1/2.)
point2 = np.array([900, 600])
shrunk2 = ...  # <-- your code here
print("shrunk to one third:", shrunk2)""")

# --- Self-check ---
md("""## ✅ Self-check — run this cell

If every exercise is right, this cell prints **"All exercises correct."** If one is wrong, it stops at that line and tells you which one — fix it and run this cell again.""")

code("""# Self-check: do not edit this cell, just run it.
assert np.array_equal(blue, np.array([0, 0, 255])), "Exercise 1: blue should be [0, 0, 255]"
assert np.array_equal(purple, np.array([255, 0, 255])), "Exercise 2: blue + red should be [255, 0, 255] (magenta)"
assert total_numbers == 30000, "Exercise 3: 100 x 100 x 3 should be 30000"
assert np.allclose(shrunk2, np.array([300, 200])), "Exercise 4: [900, 600] scaled by 1/3 should be [300, 200]"

print("All exercises correct. Well done.")""")

# --- Challenge ---
md("""## 🏆 Challenge (optional, harder)

What happens if you add two *photos* together, pixel by pixel? Each pixel gets brighter — and a pixel cannot go past 255, so bright areas clip to white.

Try it with two tiny 2×2 grey photos (one number per pixel). Add them, then clip the result to 255 with `np.clip(...)`. What do you get?

```python
photo_a = np.array([[100, 50], [200, 150]])
photo_b = np.array([[80, 200], [100, 150]])
# added = ... ; clipped = np.clip(added, 0, 255)
```""")

# --- Solutions ---
md("""## 🔑 Solutions — only after you tried

**Exercise 1**
```python
blue = np.array([0, 0, 255])
```

**Exercise 2**
```python
purple = blue + red   # [255, 0, 255] — magenta
```

**Exercise 3**
```python
total_numbers = width * height * channels   # 100 * 100 * 3 = 30000
```

**Exercise 4**
```python
shrunk2 = point2 * (1 / 3)   # [300, 200]
```

**Challenge**
```python
added = photo_a + photo_b
clipped = np.clip(added, 0, 255)
# [[180, 250], [255, 255]] — the bottom row clipped at 255 (pure white)
```""")

# --- Wrap-up ---
md("""## What you learned

- A vector is a list of numbers. A colour is a vector. A photo is a (very long) vector.
- Two operations: add vectors, scale a vector by one number.
- Four rules (closure, zero vector, additive inverse, distributivity) keep those operations safe — that is what makes a set of vectors a *vector space*.
- Basis + dimension: colours need 3 basis vectors (red, green, blue), so colour space has dimension 3.
- Scaling a vector shrinks or grows a photo. Matrices do the same thing, more generally.

## How this connects to AI

A neural network is, at its core, a machine that takes a vector in and gives a vector out. The photo goes in as a long vector (30,000 numbers for a small colour photo). Each layer transforms that vector — stretches it, rotates it, squeezes it into fewer numbers — until the last layer outputs a short vector: the answer. In StrokeScope, the answer is 2 numbers: where the ball is. Training is the process of finding the transformations that make those answers right. Every one of those transformations is built from the two operations and four rules you just ran in code. That is why vectors come first: they are the raw material of everything the network does.

**Next lab:** Lab 02 — Matrices. One matrix will shrink, rotate and flip a photo in a single step, and we will build the resize matrix from Post 2: `[[1/3, 0], [0, 1/3]]`.""")

out = "lab-01-vectors.ipynb"
nbf.write(nb, out)
print(f"Wrote {out} with {len(nb.cells)} cells")

# Verify: execute the teaching cells in order in a fresh namespace.
# Exercise cells contain "..." placeholders, so they are skipped here;
# instead we set the correct answers (the solutions) and then run the
# self-check cell, which proves the checks themselves are correct.
ns = {}
for i, cell in enumerate(nb.cells):
    if cell.cell_type != "code":
        continue
    if "..." in cell.source and "Exercise" in cell.source:
        continue  # exercise placeholder cell — verified via solutions below
    if "Self-check" in cell.source:
        continue  # self-check cell — run separately after setting solutions
    try:
        exec(compile(cell.source, f"<cell {i}>", "exec"), ns)
    except Exception as e:
        print(f"FAILED at code cell {i}: {type(e).__name__}: {e}")
        raise SystemExit(1)

# Now apply the solutions and re-run the self-check cell to prove it passes.
# (width/height/channels and point2 are defined inside the skipped exercise
# cells, so set them here exactly as the exercise states them.)
ns["width"], ns["height"], ns["channels"] = 100, 100, 3
ns["point2"] = np.array([900, 600])
ns["blue"] = np.array([0, 0, 255])
ns["purple"] = ns["blue"] + ns["red"]
ns["total_numbers"] = ns["width"] * ns["height"] * ns["channels"]
ns["shrunk2"] = ns["point2"] * (1 / 3)
self_check = [c for c in nb.cells if c.cell_type == "code" and "Self-check" in c.source][0]
exec(compile(self_check.source, "<self-check>", "exec"), ns)
print("All code cells executed cleanly, and the self-check passes with the solutions.")
