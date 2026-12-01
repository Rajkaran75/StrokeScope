"""Build Lab 02 — Matrices (Applied AI Lab course).

Creates labs/lab-02-matrices.ipynb (nbformat v4).
Run: python3 build_lab02.py
The notebook is designed to run in Google Colab (free, no install) or local Jupyter.
All code cells are executed here first to verify they run cleanly.

Content drawn from the researched resource spine (see course README):
- Boyd & Vandenberghe, VMLS — applied framing, least-squares-first, Python companion
- Hefferon, Linear Algebra — exercise style + worked answers (GFDL / CC BY-SA)
- MML Book Ch. 2-4 — matrix decompositions, ML notation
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
md("""# Lab 02 — Matrices: One Matrix Moves a Whole Photo

**Course:** Applied AI Lab · Year 1, Week 2 (Linear Algebra)
**Pairs with:** Post 2, "AI ਦੀ ਨੀਂਹ : Linear Algebra"
**Run it:** Open this file in [Google Colab](https://colab.research.google.com) (free, runs in your browser, nothing to install) or in Jupyter on your own computer. Run the cells top to bottom: click a cell, press **Shift + Enter**.

**What you will learn**
- What a matrix is — a table of numbers — and why one number is not enough.
- A matrix is a *transformation*: it moves every vector the same way.
- Matrix × vector: what the multiplication actually does (a mix of the columns).
- Matrix × matrix: doing two transformations in one step — and why the order matters.
- The identity matrix (do nothing) and the inverse (undo it).
- The determinant as a scale factor: how much area a matrix keeps.
- A neural-network layer is just a matrix, a bias, and an activation.

**How this lab works**
- Read the short context first, then run the code.
- Cells marked **✏️ Exercise** are yours to fill in — replace the `...` with your code.
- Run the **Self-check** cell at the end: it tells you if your answers are right.
- Solutions are at the very bottom. Try first, peek only if you are stuck.""")

# --- Setup ---
code("""import numpy as np
print("NumPy version:", np.__version__)""")

# --- Section 1: Why matrices? ---
md("""## 1. Why matrices? (the context first)

In Lab 01 you shrank a photo point with a single number: multiply the point `[800, 600]` by `0.5` and it lands at `[400, 300]`. One number, one job — shrink everything by the same amount.

But a photo job is rarely that simple. What if you want to shrink the width by a third and the height by a half — a different amount in each direction? What if you want to *rotate* the photo, or *flip* it left-to-right like a mirror? One number cannot do any of that. A single number can only stretch or squash everything equally, in every direction at once.

So we need a bigger tool: a **matrix**. A matrix is a table of numbers — rows and columns — that describes a *transformation*: a rule for moving every point in a space. Where a vector is a list of numbers, a matrix is a grid of numbers. And where a scalar moves a point along one line, a matrix can move it anywhere: shrink it, stretch it, rotate it, flip it — all in one step.

Here is the baseline you already know, and the step up from it:

- **Lab 01 (scalar):** one number, `0.5`, shrinks a point by half in *both* directions.
- **Lab 02 (matrix):** a 2×2 table, `[[0.5, 0], [0, 0.5]]`, does exactly the same job — and by changing the numbers in the table you can shrink, rotate and flip, without changing the operation.

The operation never changes: it is always "matrix times vector". Only the table changes. That is the whole power of matrices — one operation, every transformation.""")

code("""# The resize matrix from Post 2: shrink by 1/2 in both directions.
# A matrix is a table of numbers — rows and columns.
shrink_half = np.array([[0.5, 0],
                        [0, 0.5]])
point = np.array([800, 600])

print("original point:", point)
print("after the matrix:", shrink_half @ point)
# [400, 300] — the same answer as Lab 01, but now a matrix did it.

# The StrokeScope resize: every frame is scaled from 1920 wide to 640 wide.
# 640 / 1920 = 1/3, so the resize matrix is [[1/3, 0], [0, 1/3]].
resize = np.array([[1/3, 0],
                   [0, 1/3]])
ball = np.array([1216, 497])   # ball position in the 1920 frame (from Lab 01)

print("ball in the 1920 frame:", ball)
print("ball in the 640 frame:", resize @ ball)
print("rounded to whole pixels:", np.round(resize @ ball))
# [405, 166] — the same ball, the same place, in a smaller frame.""")

# --- Section 2: Matrix x vector = mix of columns ---
md("""## 2. What matrix × vector really does

A matrix looks like a table, but the useful way to read it is by **columns**. Each column of a matrix tells you where one basis vector goes.

Remember the basis from Lab 01: `[1, 0]` (one step across) and `[0, 1]` (one step down). Now look at the resize matrix `[[1/3, 0], [0, 1/3]]`:

- Column 1 is `[1/3, 0]` — that is where `[1, 0]` lands: one step across becomes one third of a step across.
- Column 2 is `[0, 1/3]` — that is where `[0, 1]` lands: one step down becomes one third of a step down.

So multiplying a matrix by a vector is just this: **take the vector's numbers as weights, and mix the columns in those proportions.** The point `[800, 600]` means "800 of column 1, 600 of column 2". Run the code and check it by hand — the two answers match, because they are the same calculation written two ways.""")

code("""# Matrix x vector, done by hand: mix the columns.
M = np.array([[1/3, 0],
              [0, 1/3]])
v = np.array([800, 600])

col1 = M[:, 0]   # first column: where [1, 0] goes
col2 = M[:, 1]   # second column: where [0, 1] goes
print("column 1:", col1)
print("column 2:", col2)

by_hand = 800 * col1 + 600 * col2
print("by hand (800 of column 1 + 600 of column 2):", by_hand)
print("by matrix multiply (M @ v):", M @ v)
print("same?", np.allclose(by_hand, M @ v))
# [266.67, 200] both ways: 800/3 across, 600/3 down.""")

# --- Section 3: Matrix x matrix = composition ---
md("""## 3. Matrix × matrix: two transformations in one step

A photo app does not apply one transformation and stop. It shrinks the photo, *then* flips it, *then* rotates it. Each step is a matrix — and matrices can be multiplied together to make **one matrix that does the whole chain in a single step**. That is what matrix × matrix means: composition, doing one transformation after another.

Watch the order. In the code below, `F @ S` means "shrink first (S), then flip (F)" — you read it right to left, like putting on socks then shoes. The result is a single matrix that shrinks *and* flips in one go.

But order matters. Shrink-then-flip and flip-then-shrink happen to give the same answer here, because both matrices are simple. Rotate and flip do **not** commute: rotate-then-flip sends the point `[1, 0]` to `[0, 1]`, while flip-then-rotate sends it to `[0, -1]` — a different place entirely. Matrix multiplication is not like ordinary multiplication: `A @ B` is usually not the same as `B @ A`. That is not a flaw — it is the reason matrices can describe real sequences of actions, where doing things in a different order really does give a different result.""")

code("""S = np.array([[0.5, 0], [0, 0.5]])   # shrink by half
F = np.array([[-1, 0], [0, 1]])          # flip left-right (mirror)
p = np.array([800, 600])

# Two steps, one at a time:
two_steps = F @ (S @ p)
print("shrink, then flip:", two_steps)   # [-400, 300]

# One matrix that does both: F @ S (read right to left: S first, then F)
one_matrix = F @ S
print("the combined matrix (F @ S):")
print(one_matrix)
print("one step with the combined matrix:", one_matrix @ p)   # [-400, 300]

# Order matters: rotate, then flip — versus flip, then rotate.
R = np.array([[0, -1], [1, 0]])   # rotate 90 degrees counter-clockwise
q = np.array([1, 0])
print("rotate then flip:", (F @ R) @ q)   # [0, 1]
print("flip then rotate:", (R @ F) @ q)   # [0, -1]
print("F @ R is not R @ F:")
print("F @ R ="); print(F @ R)
print("R @ F ="); print(R @ F)""")

# --- Section 4: Identity and inverse ---
md("""## 4. Identity (do nothing) and inverse (undo it)

Every good system needs a "do nothing" and an "undo". Vectors have the zero vector from Lab 01 — add it and nothing changes. Matrices have the **identity matrix**: ones on the diagonal, zeros everywhere else. Multiply any vector by it and the vector comes back unchanged. It is the baseline every transformation is measured against.

And every transformation that does not destroy information has an **inverse**: a matrix that undoes it. The resize matrix `[[1/3, 0], [0, 1/3]]` shrinks by a third; its inverse is `[[3, 0], [0, 3]]`, which grows by three — apply one, then the other, and you are back where you started. A matrix times its inverse is the identity, just as a number times its reciprocal is 1.

Not every matrix has an inverse. A matrix that squashes everything flat — onto a line, or onto a single point — destroys information, and no matrix can bring it back. You will meet that case in the next section, with a determinant of zero.""")

code("""I = np.eye(2)   # the 2x2 identity matrix: [[1, 0], [0, 1]]
print("identity matrix:")
print(I)
print("I @ point:", I @ point, " <- unchanged, still", point)

# The inverse undoes the resize: shrink by 1/3, then grow by 3.
undo = np.linalg.inv(resize)
print("the inverse of the resize matrix:")
print(undo)   # [[3, 0], [0, 3]]
back = undo @ (resize @ ball)
print("ball -> resized -> un-resized:", back, " <- back to", ball)
print("resize @ undo is the identity:", np.allclose(resize @ undo, I))""")

# --- Section 5: Determinant as a scale factor ---
md("""## 5. The determinant: how much area survives

A matrix moves points — and when points move, **area** changes. The **determinant** is the single number that says how much area a matrix keeps, and whether it flips the picture like a mirror.

- The 1/3 resize has determinant 1/9. A photo shrinks to one third in each direction, so its area becomes one third × one third = one ninth of what it was.
- The flip has determinant −1. The area stays exactly 1 — nothing shrinks — but the minus sign says the picture is mirrored: left and right have swapped.
- The identity has determinant 1. Nothing changes, so the area stays 1.
- A matrix with determinant **0** squashes everything flat — a whole photo collapses onto a line. The area becomes 0, the information is gone, and (as promised) there is no inverse.

Think of the determinant as the "shrink factor for area". It is a light idea with a heavy payoff later: in Year 2, the determinant tells you whether a set of equations has a unique solution, and whether a transformation can be undone.""")

code("""# Determinant = how much area the matrix keeps (and whether it mirrors).
print("det of the 1/3 resize:", np.linalg.det(resize))   # 1/9 = 0.111...
print("det of the flip:", np.linalg.det(F))               # -1 (mirror, same area)
print("det of the identity:", np.linalg.det(I))           # 1 (nothing changes)

# A 100x100 photo has area 10,000 square pixels. After the 1/3 resize:
area = 100 * 100
print("photo area before:", area)
print("photo area after:", area * np.linalg.det(resize))  # 1111.11

# A matrix with determinant 0 squashes everything flat — no inverse exists.
flat = np.array([[1, 2], [2, 4]])
print("det of the squashing matrix:", np.linalg.det(flat))   # 0.0
print("its second row is just 2x the first row — it collapses a dimension.")""")

# --- Section 6: A neural-network layer is a matrix ---
md("""## 6. A neural-network layer is a matrix (plus a little more)

Here is the payoff. A neural network is not magic — a **layer** of a neural network is exactly three things you now know:

1. **A matrix** (the *weights*): it transforms the input vector into a new vector.
2. **A bias vector**: it shifts the result, the way adding a vector moves a point (Lab 01).
3. **An activation**: a simple rule applied to each number. The most common one, **ReLU**, just turns negatives into 0 and leaves the rest alone: `max(0, x)`.

That is the whole layer: `out = activation(W @ x + b)`. Stack layers and you get a network. In StrokeScope, the first layer takes the photo in as a long vector (30,000 numbers for a small colour photo, from Lab 01) and multiplies it by a weight matrix to squeeze it into fewer, more useful numbers. Training is the process of finding the matrices that make the final answers right — and every matrix in the network is learned the same way.

Run the tiny layer below: 2 numbers in (orange's red and green), 3 numbers out. Watch the ReLU cut a negative to zero.""")

code("""# A tiny neural-network layer: out = ReLU(W @ x + b)
# Input: orange's red and green (2 numbers). Output: 3 numbers.
x = np.array([255.0, 128.0])
W = np.array([[1.0, 0.0],
              [0.0, 1.0],
              [0.5, 0.5]])
b = np.array([0.0, -200.0, 0.0])

hidden = W @ x + b
print("before activation (W @ x + b):", hidden)   # [255, -72, 191.5]
out = np.maximum(0, hidden)                       # ReLU: negatives become 0
print("after ReLU:", out)                         # [255, 0, 191.5]
# The middle number was -72 (the green channel minus 200) — ReLU cut it to 0.
# That cut is the "bend" that lets a network learn non-linear things.""")

# --- Exercises ---
md("""## ✏️ Exercises — your turn

Replace each `...` with your own code, then run the cell. Do not look at the solutions yet — the Self-check cell below will tell you if you are right.""")

code("""# Exercise 1 — Resize the StrokeScope ball point to the 640 frame.
# The ball is at [1216, 497] in the 1920 frame. Build the 1/3 resize
# matrix yourself and apply it. (Same job as Section 1 — now it is yours.)
ball_point = np.array([1216, 497])
resize_third = ...  # <-- your code here (a 2x2 matrix)
ball_small = ...    # <-- your code here (resize_third @ ball_point)
print("ball in the 640 frame:", ball_small)""")

code("""# Exercise 2 — Rotate the point [1, 0] by 90 degrees counter-clockwise.
# The rotation matrix is [[0, -1], [1, 0]]. Where does [1, 0] land?
rot90 = np.array([[0, -1], [1, 0]])
q = np.array([1, 0])
rotated = ...  # <-- your code here
print("rotated:", rotated)""")

code("""# Exercise 3 — Compose: shrink by 1/2, then flip left-right.
# Build ONE matrix that does both, and apply it to [800, 600].
# (Careful with the order: which matrix goes on the left?)
shrink = np.array([[0.5, 0], [0, 0.5]])
flip = np.array([[-1, 0], [0, 1]])
both = ...            # <-- your code here (flip @ shrink, or shrink @ flip?)
p3 = np.array([800, 600])
composed_point = ...  # <-- your code here
print("shrunk, then flipped:", composed_point)""")

code("""# Exercise 4 — How much area does the 1/3 resize keep?
# Compute the determinant of the 1/3 resize matrix, then the area of a
# 100x100 photo after the resize. (Area before = 100 * 100 = 10,000.)
det_value = ...  # <-- your code here (np.linalg.det of the 1/3 matrix)
new_area = ...   # <-- your code here (100 * 100 * det_value)
print("determinant:", det_value)
print("photo area after resize:", new_area)""")

code("""# Exercise 5 — A tiny neural-network layer, by hand.
# Input x5 = [255, 128]. Weights W5 and bias b5 are given.
# Compute h5 = W5 @ x5 + b5, then apply ReLU (negatives become 0).
x5 = np.array([255.0, 128.0])
W5 = np.array([[1.0, 0.0], [0.0, 1.0]])
b5 = np.array([10.0, -300.0])
h5 = ...         # <-- your code here
layer_out = ...  # <-- your code here (np.maximum(0, h5))
print("layer output:", layer_out)""")

# --- Self-check ---
md("""## ✅ Self-check — run this cell

If every exercise is right, this cell prints **"All exercises correct."** If one is wrong, it stops at that line and tells you which one — fix it and run this cell again.""")

code("""# Self-check: do not edit this cell, just run it.
assert np.allclose(ball_small, np.array([1216/3, 497/3])), "Exercise 1: the ball at [1216, 497] scaled by 1/3 should be about [405.33, 165.67]"
assert np.array_equal(rotated, np.array([0, 1])), "Exercise 2: rotating [1, 0] by 90 degrees should give [0, 1]"
assert np.allclose(composed_point, np.array([-400, 300])), "Exercise 3: shrink by 1/2 then flip should send [800, 600] to [-400, 300]"
assert np.isclose(det_value, 1/9), "Exercise 4: det of the 1/3 resize matrix should be 1/9"
assert np.isclose(new_area, 10000/9), "Exercise 4: a 100x100 photo (area 10,000) scaled by 1/9 should be about 1111.11"
assert np.array_equal(layer_out, np.array([265.0, 0.0])), "Exercise 5: the layer output should be [265, 0] (the -172 is cut to 0 by ReLU)"

print("All exercises correct. Well done.")""")

# --- Challenge ---
md("""## 🏆 Challenge (optional, harder)

A matrix can move **many points at once**. Put the four corners of an 800×600 photo into one matrix — each corner is a *column* — and transform all four with the 1/3 resize matrix in a single multiplication.

```python
corners = np.array([[0, 800, 0, 800],
                    [0, 0, 600, 600]])
# small = ...   # resize @ corners — what are the four new corners?
```

What do you get? And what is the determinant of a matrix that shrinks x by 1/3 but *stretches* y by 2 — `[[1/3, 0], [0, 2]]`? (Hint: for a diagonal matrix, the determinant is just the product of the diagonal numbers. Does the photo's area grow or shrink?)""")

# --- Solutions ---
md("""## 🔑 Solutions — only after you tried

**Exercise 1**
```python
resize_third = np.array([[1/3, 0], [0, 1/3]])
ball_small = resize_third @ ball_point   # [405.33, 165.67]
```

**Exercise 2**
```python
rotated = rot90 @ q   # [0, 1]
```

**Exercise 3**
```python
both = flip @ shrink   # flip goes on the LEFT: it acts second
composed_point = both @ p3   # [-400, 300]
# (shrink @ flip would flip first, then shrink — here it gives the same
#  numbers, because both matrices are diagonal. In general it does not.)
```

**Exercise 4**
```python
det_value = np.linalg.det(np.array([[1/3, 0], [0, 1/3]]))   # 1/9 = 0.111...
new_area = 100 * 100 * det_value   # 1111.11
```

**Exercise 5**
```python
h5 = W5 @ x5 + b5            # [265, -172]
layer_out = np.maximum(0, h5)   # [265, 0] — ReLU cut the -172 to 0
```

**Challenge**
```python
small = resize @ corners
# [[0, 266.67, 0, 266.67], [0, 0, 200, 200]]
# The four corners are now (0,0), (266.67, 0), (0, 200), (266.67, 200).
# det of [[1/3, 0], [0, 2]] = (1/3) * 2 = 2/3 — the area shrinks to 2/3,
# because the x-shrink (1/3) beats the y-stretch (2).
```""")

# --- Wrap-up ---
md("""## What you learned

- A matrix is a table of numbers that describes a transformation — it moves every vector the same way.
- Matrix × vector is a mix of the matrix's columns, weighted by the vector's numbers.
- Matrix × matrix is composition: one matrix that does two transformations in a row. Order matters — `A @ B` is usually not `B @ A`.
- The identity matrix changes nothing; the inverse undoes a transformation (and only exists when nothing is squashed flat).
- The determinant is the area scale factor: 1/9 for the 1/3 resize, −1 for a mirror, 0 for a squash.
- A neural-network layer is `out = activation(W @ x + b)` — a matrix, a bias, and a cut like ReLU.

## How this connects to AI

Every layer of a neural network is a matrix. The network takes a vector in, multiplies it by a weight matrix, adds a bias, bends it with an activation — and repeats that, layer after layer, until the last layer outputs the answer. Training is the search for the matrices that make those answers right. The resize you built in this lab is the same operation StrokeScope runs on every frame before the model sees it: the 640 resize is the matrix `[[1/3, 0], [0, 1/3]]`, applied to every point in the frame. Matrices are not a detour from AI — they are the machine AI is built from.

## Go further (free resources)

- **Hefferon, *Linear Algebra*** — the chapter on linear maps, with worked answers to every exercise: https://hefferon.net/linearalgebra/
- **Boyd & Vandenberghe, *VMLS*** — the applied view: every matrix idea motivated by a real data example: https://www.stanford.edu/~boyd/vmls/
- **Deisenroth, Faisal & Ong, *Mathematics for Machine Learning*, Ch. 2** — matrices in ML notation: https://mml-book.com
- **MIT OCW 18.06, Strang** — problem sets and exams on matrices and linear maps: https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/pages/study-materials/

**Next lab:** Lab 03 — Dot product & similarity. How does AI measure "how alike" two things are? The answer is one number: the dot product.""")

out = "lab-02-matrices.ipynb"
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
# (Exercise-cell variables are defined inside the skipped cells, so set them
# here exactly as the exercises state them.)
ns["ball_point"] = np.array([1216, 497])
ns["resize_third"] = np.array([[1/3, 0], [0, 1/3]])
ns["ball_small"] = ns["resize_third"] @ ns["ball_point"]
ns["rot90"] = np.array([[0, -1], [1, 0]])
ns["q"] = np.array([1, 0])
ns["rotated"] = ns["rot90"] @ ns["q"]
ns["shrink"] = np.array([[0.5, 0], [0, 0.5]])
ns["flip"] = np.array([[-1, 0], [0, 1]])
ns["both"] = ns["flip"] @ ns["shrink"]
ns["p3"] = np.array([800, 600])
ns["composed_point"] = ns["both"] @ ns["p3"]
ns["det_value"] = np.linalg.det(np.array([[1/3, 0], [0, 1/3]]))
ns["new_area"] = 100 * 100 * ns["det_value"]
ns["x5"] = np.array([255.0, 128.0])
ns["W5"] = np.array([[1.0, 0.0], [0.0, 1.0]])
ns["b5"] = np.array([10.0, -300.0])
ns["h5"] = ns["W5"] @ ns["x5"] + ns["b5"]
ns["layer_out"] = np.maximum(0, ns["h5"])
self_check = [c for c in nb.cells if c.cell_type == "code" and "Self-check" in c.source][0]
exec(compile(self_check.source, "<self-check>", "exec"), ns)
print("All code cells executed cleanly, and the self-check passes with the solutions.")
