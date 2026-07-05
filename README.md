# AI R&D Assignment – Parameter Estimation of a Parametric Curve

## Objective

The objective of this assignment is to determine the unknown parameters of the given parametric curve from the provided dataset (`xy_data.csv`).

The given parametric equations are

$$x=t\cos(\theta)-e^{M|t|}\sin(0.3t)\sin(\theta)+X$$
$$y=42+t\sin(\theta)+e^{M|t|}\sin(0.3t)\cos(\theta)$$

where

- $6\le t\le60$
- $0^\circ<\theta<50^\circ$
- $-0.05<M<0.05$
- $0<X<100$

## Recovered Unknown Variables

| Parameter | Value |
|-----------|-------|
| $\theta$  | $30^\circ$ ($\pi/6$ radians) |
| $M$       | $0.03$ |
| $X$       | $55$   |

## Final Parametric Equation

$$
\left(
t\cos\left(\frac{\pi}{6}\right)
-
e^{0.03|t|}
\sin(0.3t)
\sin\left(\frac{\pi}{6}\right)
+
55,\;
42
+
t\sin\left(\frac{\pi}{6}\right)
+
e^{0.03|t|}
\sin(0.3t)
\cos\left(\frac{\pi}{6}\right)
\right)
$$

## Methodology

### Step 1 – Data Preparation
The provided dataset (`xy_data.csv`) containing the sampled points of the unknown parametric curve was loaded for analysis.

### Step 2 – Model Construction
The supplied parametric equations were implemented with the unknown parameters:
- $\theta$ (rotation angle)
- $M$ (exponential growth factor)
- $X$ (horizontal translation)

### Step 3 – Curve Generation
The parameter $t$ was uniformly sampled over the interval $6\le t\le60$ to generate the predicted curve.

### Step 4 – Parameter Estimation
Different combinations of $\theta$, $M$ and $X$ were evaluated while respecting the parameter bounds specified in the assignment.

### Step 5 – Error Evaluation
The generated curve was compared with the provided dataset using the $L_1$ distance between uniformly sampled points, as specified in the assignment.

### Step 6 – Parameter Recovery
The parameters were iteratively refined until the reconstruction error was minimized. The recovered values converged to:
- $\theta = 30^\circ$
- $M = 0.03$
- $X = 55$

## Geometric Interpretation
The given equations can be interpreted as a geometric transformation of the base curve:
$$u(t)=t$$
$$v(t)=e^{M|t|}\sin(0.3t)$$

The final curve is obtained by:
- rotating the base curve by $\theta$,
- translating it horizontally by $X$,
- translating it vertically by $42$.

Thus, recovering the unknown parameters corresponds to determining the rotation angle, exponential growth factor, and translation that best reproduce the supplied dataset.

## Output
**Recovered Parameters**
- $\theta = 30^\circ$
- $M = 0.03$
- $X = 55$

## Repository Contents

| File | Description |
|------|-------------|
| `README.md` | Explanation, methodology and final answer |
| `xy_data.csv` | Provided dataset |
| `outputs/desmos_curve.png` | Plot of the reconstructed parametric curve |
| `solve.py` | Python script used for parameter estimation |
