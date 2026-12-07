"""Build Lab 03 — Dot Product & Similarity (Applied AI Lab course).

Creates labs/lab-03-dot-product.ipynb (nbformat v4).
Run: python3 build_lab03.py
The notebook is designed to run in Google Colab (free, no install) or local Jupyter.
All code cells are executed here first to verify they run cleanly.

Content drawn from the researched resource spine (see course README):
- Boyd & Vandenberghe, VMLS — applied framing, least-squares-first, Python companion
- Hefferon, Linear Algebra — exercise style + worked answers (GFDL / CC BY-SA)
- MML Book Ch. 2-3 — dot product, norms, angles in ML notation
- Strang, MIT OCW 18.06 — problem-set style
All explanations below are original. MML and VMLS are free to read but NOT
open-licence, so no text is copied from them — they are linked as further reading.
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
md("""# Lab 03 — Dot Product & Similarity: How Alike Are Two Things?

**Course:** Applied AI Lab · Year 1, Week 3 (Linear Algebra)
**Pairs with:** Post 2, "AI ਦੀ ਨੀਂਹ : Linear Algebra" (the photo/colour numbers)
**Run it:** Open this file in [Google Colab](https://colab.research.google.com) (free, runs in your browser, nothing to install) or in Jupyter on your own computer. Run the cells top to bottom: click a cell, press **Shift + Enter**.

**What you will learn**
- The dot product — in school called the scalar product: one number that says how much two vectors agree.
- Length — in school you called it magnitude (|a|); in AI it is also called the norm, written ‖a‖: how long a vector is, and how to make a unit vector.
- Cosine similarity: the angle between two vectors, as a number from −1 to 1.
- The brightness trap: why cosine similarity ignores size — and when that bites.
- Projection: splitting a vector into "along" and "across" parts.
- Where the dot product already lives: inside every neural-network layer, and inside StrokeScope's ball tracking.

**How this lab works**
- Read the short context first, then run the code.
- Cells marked **✏️ Exercise** are yours to fill in — replace the `...` with your code.
- Run the **Self-check** cell at the end: it tells you if your answers are right.
- Solutions are at the very bottom. Try first, peek only if you are stuck.""")

# --- Setup ---
code("""import numpy as np
print("NumPy version:", np.__version__)""")

# --- Section 1: Why similarity? ---
md("""## 1. Why "how alike?" is the question AI keeps asking

In Lab 01 a photo became a vector of numbers. In Lab 02 a matrix moved those vectors around. Now comes the question AI asks more than any other: **how alike are two things?**

StrokeScope asks it every single frame. The ball was at `[1216, 497]` in one frame — in the next frame there are three orange-ish blobs. Which one is the ball? The model cannot ask a human. It has to *measure* likeness: compare each blob's colour vector with the ball's colour vector, and pick the closest match. Same question, different clothes, everywhere in AI:

- **Search:** is this document like the one you asked for?
- **Recommendation:** is this film like the ones you loved?
- **Vision:** is this patch of pixels like the ball I saw a moment ago?

"Alike" needs a number, not a feeling. The dot product is that number — one number, built from two vectors, that says how much they point the same way.""")

code("""# The ball's colour, as a vector (from Lab 01 / Post 2): orange [255, 128, 0].
ball_colour = np.array([255, 128, 0])

# Three blobs in the next frame. Which one is the ball?
candidate_a = np.array([240, 120, 5])    # another orange
candidate_b = np.array([255, 255, 255])  # white (a cup? a shirt?)
candidate_c = np.array([0, 128, 0])      # green (the table)

print("ball colour:   ", ball_colour)
print("candidate A:   ", candidate_a)
print("candidate B:   ", candidate_b)
print("candidate C:   ", candidate_c)
# Your eyes say A. By the end of this lab you will have a number that says A too.""")

# --- Section 2: Dot product ---
md("""## 2. The dot product: multiply matching numbers, then add

The **dot product** — in school, the **scalar product** — of two vectors is simple arithmetic: multiply the numbers that sit in the same position, then add the results up.

$$\\mathbf{a} \\cdot \\mathbf{b} = a_1 b_1 + a_2 b_2 + a_3 b_3 + \\dots$$

For the ball's orange `[255, 128, 0]` and candidate A `[240, 120, 5]`:

$$255 \\times 240 + 128 \\times 120 + 0 \\times 5 = 61{,}200 + 15{,}360 + 0 = 76{,}560$$

A big number — but big compared to what? 76,560 on its own means nothing, because the dot product grows with the *lengths* of the vectors as well as with their agreement. A long vector dotted with itself is huge; a short one dotted with itself is small. So the dot product is a raw score, not a finished answer. The rest of this lab turns it into one: first length, then angle.

Two quick facts worth holding onto. The dot product is **commutative** — `a · b` is the same as `b · a`, so the order doesn't matter. (In AI you will also hear it called symmetric.) And when two vectors are **perpendicular**, their dot product is exactly 0: they agree on nothing. `[1, 0] · [0, 1] = 0` — one step across, one step down, no overlap at all.""")

code("""# The dot product: multiply matching entries, then add.
a = np.array([255, 128, 0])
b = np.array([240, 120, 5])

by_hand = 255*240 + 128*120 + 0*5
print("by hand:", by_hand)            # 76560
print("with NumPy (a @ b):", a @ b)    # 76560 — the @ operator is the dot product for vectors
print("np.dot gives the same:", np.dot(a, b))

# Perpendicular vectors agree on nothing: dot product 0.
print("[1, 0] . [0, 1] =", np.array([1, 0]) @ np.array([0, 1]))   # 0
# Opposite vectors disagree as much as possible: dot product is negative.
print("[1, 0] . [-1, 0] =", np.array([1, 0]) @ np.array([-1, 0])) # -1""")

# --- Section 3: Length / norm ---
md("""## 3. Length: a vector dotted with itself

How long is a vector? The dot product answers that too: **a vector dotted with itself is its length squared.**

$$\\|\\mathbf{a}\\|^2 = \\mathbf{a} \\cdot \\mathbf{a} = a_1^2 + a_2^2 + a_3^2 + \\dots$$

So the length — the **magnitude** you know from school, also called the **norm** in AI and university, written $\\|\\mathbf{a}\\|$ — is the square root of that sum. The orange ball colour `[255, 128, 0]` has length $\\sqrt{255^2 + 128^2} = \\sqrt{81{,}409} \\approx 285.32$. White `[255, 255, 255]` is longer: $\\sqrt{3 \\times 255^2} \\approx 441.67$, because it has three big numbers instead of two.

Divide a vector by its own length and you get a **unit vector** — length exactly 1, pointing the same way. Unit vectors are the great leveller of this lab: once every vector is length 1, the dot product stops depending on size and depends only on direction. That is the whole trick behind cosine similarity, next section.""")

code("""# Length (norm): sqrt of the vector dotted with itself.
orange = np.array([255, 128, 0])
white = np.array([255, 255, 255])

print("orange dotted with itself:", orange @ orange)          # 81409
print("length of orange:", np.linalg.norm(orange))            # 285.32...
print("length of white:", np.linalg.norm(white))              # 441.67...

# A unit vector: same direction, length exactly 1.
orange_unit = orange / np.linalg.norm(orange)
print("orange as a unit vector:", orange_unit)                # [0.894, 0.449, 0]
print("its length:", np.linalg.norm(orange_unit))             # 1.0
# The numbers 0.894 and 0.449 are the fractions of the length in each direction:
# most of the orange points along red, about half as much along green, none along blue.""")

# --- Section 4: Cosine similarity ---
md("""## 4. Cosine similarity: the angle, as a number from −1 to 1

Here is the geometry the dot product was hiding. For any two vectors:

$$\\mathbf{a} \\cdot \\mathbf{b} = \\|\\mathbf{a}\\| \\, \\|\\mathbf{b}\\| \\, \\cos(\\theta)$$

where $\\theta$ is the **angle** between them. Rearrange it, and the angle falls out:

$$\\cos(\\theta) = \\frac{\\mathbf{a} \\cdot \\mathbf{b}}{\\|\\mathbf{a}\\| \\, \\|\\mathbf{b}\\|}$$

This is **cosine similarity**: the dot product of the two *unit* vectors. It always lands between −1 and 1, and it reads like a verdict:

- **1** — same direction, angle 0°. Identical, as far as direction cares.
- **0** — perpendicular, angle 90°. Nothing in common.
- **−1** — opposite directions, angle 180°. As different as it gets.

Run the code: the ball's orange against candidate A (another orange) scores **0.9998** — an angle of just 1.07°, practically the same colour. Against white it scores **0.775** (39.2° apart). Against the green table it scores **0.449** (63.3° apart). Your eyes said A — now the number says A too, and it says *how much* more like the ball A is than B or C.""")

code("""# Cosine similarity: dot product of the unit vectors.
def cosine_similarity(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

ball = np.array([255, 128, 0])
cand_a = np.array([240, 120, 5])    # another orange
cand_b = np.array([255, 255, 255])  # white
cand_c = np.array([0, 128, 0])      # green table

for name, cand in [("A (orange)", cand_a), ("B (white)", cand_b), ("C (green)", cand_c)]:
    sim = cosine_similarity(ball, cand)
    angle = np.degrees(np.arccos(sim))
    print(f"ball vs {name}: similarity {sim:.4f}, angle {angle:.1f} degrees")

# Candidate A wins by a mile: 0.9998, barely 1 degree apart.
# That is the number StrokeScope needs: pick the highest similarity, and it is the ball.""")

# --- Section 5: The brightness trap ---
md("""## 5. The brightness trap: cosine similarity ignores size

Cosine similarity has one blind spot, and it matters. It only looks at **direction**, never at **length**. A bright white `[255, 255, 255]` and a dim grey `[100, 100, 100]` point in exactly the same direction — so their cosine similarity is **1.0**, a perfect match, even though one is two and a half times brighter.

That is a feature when you want it (the same orange ball in a bright hall and a dim hall should still match) and a bug when you don't (a white cup and a grey shadow are not the same thing just because their colour *ratios* match). The fix is to remember what you threw away: check the lengths too. Two vectors are truly alike only when both their direction *and* their length are close — direction by cosine similarity, length by comparing norms.

The same warning applies to the raw dot product from Section 2, in reverse: the dot product *does* grow with length, so a long vector scores high against everything. That is why AI almost always compares unit vectors (cosine similarity) instead of raw dot products — unless the length itself is part of the signal, which is exactly the case in the next section's neural-network layer.""")

code("""# The brightness trap: same direction, different length -> similarity 1.0 anyway.
bright_white = np.array([255, 255, 255])
dim_grey = np.array([100, 100, 100])

print("cosine similarity, bright white vs dim grey:",
      cosine_similarity(bright_white, dim_grey))   # 1.0 — a perfect match?!
print("but their lengths differ:",
      np.linalg.norm(bright_white), "vs", np.linalg.norm(dim_grey))  # 441.67 vs 173.21
print("and their raw dot product:", bright_white @ dim_grey)         # 76500
# Lesson: similarity 1.0 means "same direction", not "same vector".
# To tell bright from dim, compare the norms as well as the angle.""")

# --- Section 6: Projection ---
md("""## 6. Projection: splitting a vector into "along" and "across"

The dot product does one more job: it **projects** — it splits a vector into the part that goes *along* another vector and the part that goes *across* it.

Take the photo point `[800, 600]` from Lab 01 and the diagonal direction `[1, 1]` (made a unit vector by dividing by $\\sqrt{2}$). The dot product of the point with that unit direction is **989.95** — that is how far the point travels *along* the diagonal. Multiply back by the direction and you get the projection itself: `[700, 700]`. The rest of the point, `[100, -100]`, is the part that goes *across* the diagonal. Along plus across adds back to the original point, exactly.

Why does AI care? Because projection is how a model asks "how much of *this* is in *that*?" A neural network's first layer does it constantly (next section). And in Year 2, projection becomes **least squares**: the best-fitting line through data is the projection of the answers onto the columns of the data matrix. Same operation, bigger stage.""")

code("""# Projection: split [800, 600] into along-the-diagonal and across-it.
v = np.array([800.0, 600.0])
direction = np.array([1.0, 1.0]) / np.sqrt(2)   # unit vector along the diagonal

along_amount = v @ direction                      # 989.95 — how far along the diagonal
along = along_amount * direction                  # [700, 700] — the projection itself
across = v - along                                # [100, -100] — the leftover part
print("along the diagonal:", along)
print("across the diagonal:", across)
print("along + across =", along + across, " <- back to", v)
print("check: the across part is perpendicular to the direction:",
      across @ direction)   # 0.0 (up to rounding) — perpendicular means dot product 0""")

# --- Section 7: Dot product inside a neural layer + tracking ---
md("""## 7. The dot product is already inside your neural network

Remember Lab 02's layer: `out = ReLU(W @ x + b)`. Look at it again, one row at a time. A matrix times a vector is **a list of dot products** — each row of the matrix, dotted with the input vector:

- Row 1 `[1, 0]` dotted with orange `[255, 128]` gives 255 — "how much red is in this pixel?"
- Row 2 `[0, 1]` dotted with it gives 128 — "how much green?"
- Row 3 `[0.5, 0.5]` dotted with it gives 191.5 — "how much red-and-green together?"

Each row is a *question* written as a vector, and the dot product is the answer: how much of that question is in this input. Training a network is, at bottom, learning better questions — rows whose dot products separate a ball from a cup, a rally from a pause.

And StrokeScope's tracking is the same idea turned outward. The ball was at `[1216, 497]` in one frame and `[1250, 480]` in the next — a jump of **38.01 pixels**. Between frames the ball cannot teleport, so the tracker keeps the candidates near the last position, compares their colour vectors with the ball's by cosine similarity, and picks the best match. Direction (cosine) says *which* blob is the ball; distance (the 38-pixel jump) says *where* it can plausibly be. That pair — similarity plus distance — is the whole tracking problem, and you now own both halves of it.""")

code("""# A matrix times a vector is a list of dot products — one per row.
W = np.array([[1.0, 0.0],
              [0.0, 1.0],
              [0.5, 0.5]])
x = np.array([255.0, 128.0])   # orange's red and green
print("W @ x:", W @ x)                        # [255, 128, 191.5]
print("row by row:", [W[i] @ x for i in range(3)])  # same three numbers

# Tracking across frames: how far did the ball jump?
p1 = np.array([1216.0, 497.0])   # ball position, frame 1
p2 = np.array([1250.0, 480.0])   # ball position, frame 2
jump = p2 - p1
print("jump between frames:", jump)                    # [34, -17]
print("jump length (pixels):", np.linalg.norm(jump))   # 38.01
print("cosine similarity of the two positions:",
      cosine_similarity(p1, p2))   # 0.9998 — nearly the same direction from the origin""")

# --- Exercises ---
md("""## ✏️ Exercises — your turn

Replace each `...` with your own code, then run the cell. Do not look at the solutions yet — the Self-check cell below will tell you if you are right.""")

code("""# Exercise 1 — Dot product by hand.
# Compute [3, 4] . [2, 1] two ways: by hand (3*2 + 4*1) and with @.
a1 = np.array([3, 4])
b1 = np.array([2, 1])
dot_by_hand = ...   # <-- your code here (3*2 + 4*1)
dot_with_at = ...   # <-- your code here (a1 @ b1)
print("by hand:", dot_by_hand)
print("with @:", dot_with_at)""")

code("""# Exercise 2 — Length and unit vector.
# The vector [3, 4] has length 5. Compute its length with np.linalg.norm,
# then divide by the length to get its unit vector.
v2 = np.array([3.0, 4.0])
length2 = ...       # <-- your code here
unit2 = ...         # <-- your code here (v2 / length2)
print("length:", length2)
print("unit vector:", unit2)""")

code("""# Exercise 3 — Cosine similarity, orange vs yellow.
# Orange [255, 128, 0] vs yellow [255, 220, 0]. Are they as alike as the
# two oranges in Section 4 (0.9998)? Compute the similarity.
orange3 = np.array([255, 128, 0])
yellow3 = np.array([255, 220, 0])
sim3 = ...   # <-- your code here (dot product divided by the two lengths)
print("orange vs yellow similarity:", sim3)""")

code("""# Exercise 4 — Projection.
# Project [800, 600] onto the x-axis direction [1, 0].
# (Hint: the unit direction is [1, 0] itself. How far along is it?
#  What is the leftover "across" part?)
v4 = np.array([800.0, 600.0])
u4 = np.array([1.0, 0.0])
along4 = ...    # <-- your code here (the projection vector)
across4 = ...   # <-- your code here (v4 - along4)
print("along the x-axis:", along4)
print("across (the leftover):", across4)""")

code("""# Exercise 5 — Nearest neighbour: which blob is the ball?
# The ball is orange [255, 128, 0]. Three candidates below.
# Compute the cosine similarity of each with the ball, and name the winner.
ball5 = np.array([255, 128, 0])
cands5 = {"orange-ish": np.array([240, 120, 5]),
          "white": np.array([255, 255, 255]),
          "green": np.array([0, 128, 0])}
sims5 = ...    # <-- your code here (a dict: name -> cosine similarity)
best5 = ...    # <-- your code here (the name with the highest similarity)
print("similarities:", sims5)
print("the ball is:", best5)""")

# --- Self-check ---
md("""## ✅ Self-check — run this cell

If every exercise is right, this cell prints **"All exercises correct."** If one is wrong, it stops at that line and tells you which one — fix it and run this cell again.""")

code("""# Self-check: do not edit this cell, just run it.
assert dot_by_hand == 10, "Exercise 1: [3, 4] . [2, 1] should be 3*2 + 4*1 = 10"
assert dot_with_at == 10, "Exercise 1: a1 @ b1 should also be 10"
assert np.isclose(length2, 5.0), "Exercise 2: the length of [3, 4] should be 5"
assert np.allclose(unit2, np.array([0.6, 0.8])), "Exercise 2: the unit vector of [3, 4] should be [0.6, 0.8]"
assert np.isclose(sim3, 0.9697, atol=0.001), "Exercise 3: orange vs yellow similarity should be about 0.9697"
assert np.array_equal(along4, np.array([800.0, 0.0])), "Exercise 4: projecting [800, 600] onto [1, 0] should give [800, 0]"
assert np.array_equal(across4, np.array([0.0, 600.0])), "Exercise 4: the leftover part should be [0, 600]"
assert best5 == "orange-ish", "Exercise 5: the orange-ish candidate should win (similarity ~0.9998)"
assert np.isclose(sims5["orange-ish"], 0.9998, atol=0.001), "Exercise 5: the orange-ish similarity should be about 0.9998"

print("All exercises correct. Well done.")""")

# --- Challenge ---
md("""## 🏆 Challenge (optional, harder)

Two facts to prove with code, not words:

1. **Scaling does not change cosine similarity.** Take orange `[255, 128, 0]` and double it to `[510, 256, 0]`. Their cosine similarity should be exactly 1.0 — same direction, twice the length. (This is the brightness trap from Section 5, stated as a rule.)
2. **A vector dotted with itself is its length squared.** Check it for `[3, 4]`: `[3, 4] · [3, 4]` should be 25, and $5^2$ is 25.
3. **Perpendicular means dot product zero — find one.** The vector `[1, 2]` is perpendicular to `[2, -1]` (check: $1\\times2 + 2\\times(-1) = 0$). Find *another* vector perpendicular to `[1, 2]` — any one will do — and verify its dot product with `[1, 2]` is 0. (Hint: swap the numbers and flip one sign.)

```python
# doubled = orange * 2
# print(cosine_similarity(orange, doubled))   # expect 1.0
# print(np.array([3, 4]) @ np.array([3, 4]))  # expect 25
```""")

# --- Solutions ---
md("""## 🔑 Solutions — only after you tried

**Exercise 1**
```python
dot_by_hand = 3*2 + 4*1   # 10
dot_with_at = a1 @ b1     # 10
```

**Exercise 2**
```python
length2 = np.linalg.norm(v2)   # 5.0
unit2 = v2 / length2            # [0.6, 0.8]
```

**Exercise 3**
```python
sim3 = (orange3 @ yellow3) / (np.linalg.norm(orange3) * np.linalg.norm(yellow3))
# 0.9697 — yellow is close to orange (both mostly red), but not as close
# as the two oranges (0.9998). The green channel is what gives it away.
```

**Exercise 4**
```python
along4 = (v4 @ u4) * u4   # [800, 0] — the dot product 800, times the direction
across4 = v4 - along4     # [0, 600] — everything the x-axis did not capture
```

**Exercise 5**
```python
def cos_sim(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
sims5 = {name: cos_sim(ball5, c) for name, c in cands5.items()}
# {'orange-ish': 0.9998, 'white': 0.775, 'green': 0.4486}
best5 = max(sims5, key=sims5.get)   # 'orange-ish'
```

**Challenge**
```python
# 1. cosine_similarity([255, 128, 0], [510, 256, 0]) = 1.0 exactly.
# 2. [3, 4] @ [3, 4] = 9 + 16 = 25 = 5**2.
# 3. Any vector of the form [2, -1] times a number works — e.g. [4, -2],
#    or [-2, 1]. Check: [1, 2] @ [4, -2] = 4 - 4 = 0.
```""")

# --- Wrap-up ---
md("""## What you learned

- The dot product multiplies matching numbers and adds: `a · b = a₁b₁ + a₂b₂ + ...`. Perpendicular vectors score 0; opposite vectors score negative.
- A vector dotted with itself is its length squared — so length is `sqrt(a · a)`, and dividing by the length gives a unit vector.
- Cosine similarity is the dot product of two unit vectors: $\\cos(\\theta) = (\\mathbf{a} \\cdot \\mathbf{b}) / (\\|\\mathbf{a}\\| \\|\\mathbf{b}\\|)$, from −1 (opposite) through 0 (perpendicular) to 1 (same direction).
- Cosine similarity ignores brightness: bright white and dim grey score 1.0. Compare their magnitudes (norms) too when size matters.
- Projection splits a vector into "along" and "across" parts, using one dot product.
- A matrix times a vector is a list of dot products — each row is a question, the dot product is the answer. That is what a neural-network layer computes, and what a tracker uses to match the ball from frame to frame.

## How this connects to AI

"How alike are these two things?" is the question underneath search, recommendation, face matching, and tracking. The answer is almost always a dot product in disguise: turn two things into vectors, take their cosine similarity, and the highest score wins. StrokeScope does it with colour vectors across frames; a search engine does it with document vectors against your query; a recommender does it with film vectors against your taste. The vectors get bigger and are learned from data — but the comparison at the heart of it is the one you just computed by hand.

## Go further (free resources)

- **Hefferon, *Linear Algebra*** — the chapter on dot products and projections, with worked answers to every exercise: https://hefferon.net/linearalgebra/
- **Boyd & Vandenberghe, *VMLS*** — the applied view: inner products, norms and angles motivated by real data examples: https://www.stanford.edu/~boyd/vmls/
- **Deisenroth, Faisal & Ong, *Mathematics for Machine Learning*, Ch. 2–3** — dot products, norms and angles in ML notation: https://mml-book.com
- **MIT OCW 18.06, Strang** — problem sets and exams on dot products, projections and least squares: https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/pages/study-materials/

**Next lab:** Lab 04 — Eigenvalues & eigenvectors. Which directions does a matrix leave alone — and why do those directions run the whole of AI, from PageRank to principal components?""")

out = "lab-03-dot-product.ipynb"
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
ns["a1"] = np.array([3, 4])
ns["b1"] = np.array([2, 1])
ns["dot_by_hand"] = 3*2 + 4*1
ns["dot_with_at"] = ns["a1"] @ ns["b1"]
ns["v2"] = np.array([3.0, 4.0])
ns["length2"] = np.linalg.norm(ns["v2"])
ns["unit2"] = ns["v2"] / ns["length2"]
ns["orange3"] = np.array([255, 128, 0])
ns["yellow3"] = np.array([255, 220, 0])
ns["sim3"] = float(ns["orange3"] @ ns["yellow3"] / (np.linalg.norm(ns["orange3"]) * np.linalg.norm(ns["yellow3"])))
ns["v4"] = np.array([800.0, 600.0])
ns["u4"] = np.array([1.0, 0.0])
ns["along4"] = (ns["v4"] @ ns["u4"]) * ns["u4"]
ns["across4"] = ns["v4"] - ns["along4"]
ns["ball5"] = np.array([255, 128, 0])
ns["cands5"] = {"orange-ish": np.array([240, 120, 5]),
                "white": np.array([255, 255, 255]),
                "green": np.array([0, 128, 0])}
def _cos_sim(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
ns["sims5"] = {name: _cos_sim(ns["ball5"], c) for name, c in ns["cands5"].items()}
ns["best5"] = max(ns["sims5"], key=ns["sims5"].get)
self_check = [c for c in nb.cells if c.cell_type == "code" and "Self-check" in c.source][0]
exec(compile(self_check.source, "<self-check>", "exec"), ns)
print("All code cells executed cleanly, and the self-check passes with the solutions.")
