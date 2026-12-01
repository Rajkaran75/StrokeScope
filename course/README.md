# Applied AI Lab — Course (3-year weekly course for interns)

**Status:** Lab 01 built and verified (Nov 30, 2026). Course outline below is a DRAFT for Raj's review — not yet agreed.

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
| Lab 02 — Matrices | One matrix shrinks/rotates/flips a photo; build the resize matrix `[[1/3, 0], [0, 1/3]]` from Post 2 | Next |
| Lab 03 — Dot product & similarity | How AI measures "how alike" two things are | Planned |

## Lab format (modelled on SANS labs)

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
