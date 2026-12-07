# Applied AI Lab — Course (3-year weekly course for interns)

**Status:** Lab 01 built and verified (Nov 30, 2026). Lab 02 built and verified (Dec 1, 2026). Lab 03 built and verified (Dec 1, 2026). Course outline below is a DRAFT for Raj's review — not yet agreed.

## How to run the labs

**Easiest (recommended for interns): Google Colab** — free, runs in the browser, nothing to install.
1. Go to https://colab.research.google.com
2. File → Upload notebook → pick the `.ipynb` file
3. Run the cells top to bottom (click a cell, press Shift + Enter)

**Or locally:** Jupyter (`pip install notebook`, then `jupyter notebook`) or VS Code (open the `.ipynb` directly). Needs Python + NumPy.

## Labs

| Lab | Topic | Status |
|-----|-------|--------|
| [Lab 01 — Vectors](labs/lab-01-vectors.ipynb) | Vectors, the two operations, the four axioms, dimension & basis, scaling a photo point | Done & verified (22 cells, all code runs, self-check passes) |
| [Lab 02 — Matrices](labs/lab-02-matrices.ipynb) | Matrix as transformation, matrix × vector (columns), composition & order, identity & inverse, determinant as area scale, a neural-network layer | Done & verified (25 cells, all code runs, self-check passes) |
| [Lab 03 — Dot product & similarity](labs/lab-03-dot-product.ipynb) | Dot product, norm & unit vectors, cosine similarity & the brightness trap, projection, dot products inside a neural-network layer & StrokeScope tracking | Done & verified (27 cells, all code runs, self-check passes) |
| Lab 04 — Eigenvalues & eigenvectors | Which directions a matrix leaves alone | Planned |

## Resources & spine

The course is built on the best free published material, not from scratch. Full library (44 resources): the AI Course Resources page. The spine — the sources each lab is designed from:

- **Mathematics for Machine Learning (MML Book)** — Year-1 maths spine: linear algebra, calculus, probability and optimisation in one notation. Free to read at https://mml-book.com — **link + assign, do not copy** (personal-use-only licence).
- **An Introduction to Statistical Learning, Python edition (ISLP)** — Year-2 ML spine: concept → lab → applied exercises on real data, every chapter. Free at https://www.statlearning.com — **CC BY-NC-SA, openly reusable**.
- **Dive into Deep Learning (D2L)** — deep-learning spine: every section is an executable Jupyter notebook. Free at https://d2l.smola.org — **CC BY-SA, openly reusable**.
- **MIT OpenCourseWare 18.06 (Linear Algebra), 18.01 (Calculus), 18.05 (Probability & Statistics), 6.036 (Machine Learning)** — the test bank: real exams and problem sets with solutions, the only sources that publish them. Free at https://ocw.mit.edu — **CC BY-NC-SA**.
- **Hefferon, *Linear Algebra*** — openly reusable exercises, with a worked answer to every exercise. Free at https://hefferon.net/linearalgebra/ — **GFDL / CC BY-SA**.
- **Boyd & Vandenberghe, *VMLS* (Introduction to Applied Linear Algebra)** — applied framing, least-squares-first, with a Python companion. Free to read at https://www.stanford.edu/~boyd/vmls/ — **link + assign, do not copy** (free to read, not an open licence).

Rule of thumb: "free to read" is not "free to reuse". Only the openly licensed sources (ISLP, D2L, MIT OCW, Hefferon) may be adapted into course material; the rest are linked and assigned, never copied.

## Lab format

Each lab follows the same shape:
1. **Context first** — why this matters, before any definition.
2. **Baseline** — what you already know, then the new idea.
3. **Code, not just text** — every concept has a runnable cell with real numbers.
4. **✏️ Exercises** — TODO cells the learner fills in.
5. **✅ Self-check** — an assert cell that tells the learner if their answers are right.
6. **🏆 Challenge** — one harder, optional problem.
7. **🔑 Solutions** — at the very bottom, after the learner has tried.

## Course arc (DRAFT — for Raj's approval)

- **Year 1 — Foundations:** linear algebra (vectors, matrices, dot product, eigenvalues), calculus basics, probability, Python + NumPy.
- **Year 2 — Machine learning:** regression, classification, neural networks, training, overfitting, evaluation.
- **Year 3 — Building real AI:** a full project end-to-end (data → labels → model → app), plus a capstone.

Each week: one post on the page + one lab + a short test. Labs use the page's own examples (Post 2's photo/colour numbers) so the posts and labs teach the same ideas.
