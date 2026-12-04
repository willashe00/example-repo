# Overview of Response Spectrum Analysis Method

## Definition

Response spectrum analysis (RSA) is a linear analysis method that estimates peak structural response values for an envelope of potential seismic events.

## Process

### Before RSA - Modal Analysis

Before you can begin RSA, you must first conduct a modal analysis on the structure in question. Quantities from modal analysis are used as inputs in RSA calculations. The following values from modal analysis are required for RSA.

| Value                 | Definition                                                                               | Formula                                                                                           |
| --------------------- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| Modal Frequencies     | The natural frequencies of the structure                                                 | $\mathbf{K}\boldsymbol{\phi}_n = \omega_n^2\mathbf{M}\boldsymbol{\phi}_n,\ f_n = \omega_n/2\pi$ |
| Period                | Time for one full cycle of a mode's free vibration                                       | $T_n = 1/f_n = 2\pi/\omega_n$                                                                   |
| Participation Factors | Scalar value to measure contribution of a mode to a structure's overall dynamic response | $\Gamma_n = \boldsymbol{\phi}_n^T\mathbf{M}\boldsymbol{\iota}$                                  |
| Effective Mass        | Measure of a structure's physical mass participation in a modal response                 | $M_n^* = \Gamma_n^2$                                                                            |

The participation factor and effective mass formulas assume mass-normalized mode shapes, so that $\boldsymbol{\phi}_n^T\mathbf{M}\boldsymbol{\phi}_n = 1$. The influence vector $\boldsymbol{\iota}$ marks the direction of shaking. It has a value of 1 for every degree of freedom that moves with the ground in that direction.

## Step 0 — Get the Design Response Spectrum Curve

The design response spectrum curve acts as the basis by which RSA is conducted. This overview does not discuss obtaining the curve and assumes the curve as a given artifact. You must acquire this curve before moving on.

The curve gives the peak acceleration of a single-degree-of-freedom (SDOF) oscillator at each natural period. It applies to one damping ratio. Use the curve that matches the damping of your structure.

Ensure that the curve you use employs the correct damping ratio. The curve scales as damping values vary.

<img src="rsa_design_spectrum.png" alt="Example design response spectrum" width="450">

*Example design response spectrum. The dashed lines show how to read the spectral acceleration $S_{a,n}$ for a mode with period $T_n$.*

Some codes plot the curve against frequency instead of period. The two are equivalent because $f = 1/T$.

## Step 1 — Compute Spectral Acceleration Values

Using the curve in Step 0, you can find the spectral acceleration $S_{a,n}$ for each mode. Enter the curve at the modal period $T_n$ and read the value, as shown in the figure.

Each mode gets its own $S_{a,n}$. Convert to consistent units before continuing.

$$
S_a\,[\text{m/s}^2] = S_a\,[g] \times 9.81
$$

## Step 2 — Compute Peak Modal Coordinates

The modal coordinate $q_n$ is the peak amplitude of mode $n$. It scales the mode shape to its actual size.

$$
q_n = \frac{\Gamma_n\, S_{a,n}}{\omega_n^2}
$$

The ratio $S_{a,n}/\omega_n^2$ is the spectral displacement of the SDOF oscillator. The participation factor $\Gamma_n$ converts it to a modal amplitude.

## Step 3 — Compute Peak Modal Displacements and Forces

Multiply the mode shape by the modal coordinate to get the displacement of each degree of freedom.

$$
\mathbf{u}_n = \boldsymbol{\phi}_n\, q_n
$$

The equivalent static force at each degree of freedom follows from the mass and the spectral acceleration.

$$
\mathbf{f}_n = \mathbf{M}\boldsymbol{\phi}_n\, \Gamma_n S_{a,n}
$$

Check your work with $\mathbf{K}\mathbf{u}_n = \mathbf{f}_n$. Both sides must match for every mode.

## Step 4 — Compute Response Quantities for Each Mode

Use the displacements and forces from Step 3 to compute the quantities you need for design. Do this one mode at a time.

| Quantity           | Formula (mode$n$)                                 |
| ------------------ | --------------------------------------------------- |
| Story shear        | Sum of floor forces$f_{n,i}$ at and above the cut |
| Base shear         | $V_{b,n} = \sum_i f_{n,i} = M_n^*\, S_{a,n}$      |
| Story drift        | $\Delta_{n,i} = u_{n,i} - u_{n,i-1}$              |
| Overturning moment | $M_{ot,n} = \sum_i f_{n,i}\, h_i$                 |
| Floor acceleration | $a_{n,i} = \phi_{n,i}\, \Gamma_n S_{a,n}$         |

Story shear is not the same as floor force. The shear at a cut is the sum of all floor forces above it. The base shear check $V_{b,n} = M_n^* S_{a,n}$ confirms your force calculation.

Each result is a peak magnitude. It carries no information about when the peak occurs.

## Step 5 — Check Mass Participation

Confirm that the modes you included capture enough of the structure's mass. Codes commonly require at least 90% in each direction of shaking.

$$
\frac{\sum_n M_n^*}{M_{total}} \ge 0.90
$$

If the sum falls short, add more modes. You can also add a missing-mass correction. It treats the unrepresented mass as rigid, so it moves with the ground at the zero period acceleration (ZPA). Combine that correction with the modal results using SRSS.

## Step 6 — Combine Modal Responses

The modal peaks do not occur at the same time. Do not add them directly. Combine each response quantity $R$ itself, such as base shear or drift. Do not combine floor forces first.

**SRSS** (square root of the sum of the squares) works when the modal frequencies are well separated.

$$
R = \sqrt{\sum_n R_n^2}
$$

**CQC** (complete quadratic combination) works for any spacing. It is required when modes are closely spaced. A common criterion for close spacing is frequencies within 10% of each other.

$$
R = \sqrt{\sum_i \sum_j \rho_{ij}\, R_i R_j}
$$

The correlation coefficient $\rho_{ij}$ depends on the damping ratio $\zeta$ and the frequency ratio $\beta = \omega_j/\omega_i$. This form assumes the same damping in both modes.

$$
\rho_{ij} = \frac{8\zeta^2 (1+\beta)\,\beta^{3/2}}{(1-\beta^2)^2 + 4\zeta^2 \beta (1+\beta)^2}
$$

Note that $\rho_{ii} = 1$. The value falls toward zero as the modes move apart. For $\beta = 2.62$ and $\zeta = 5\%$, $\rho_{12} = 0.009$, so SRSS and CQC give nearly identical results.

Keep the sign of each modal response when using CQC. The cross terms depend on it.

## Step 7 — Combine Directional Responses

A three-dimensional analysis needs a separate RSA run for each direction of shaking: two horizontal (X and Y) and one vertical (Z). Each run uses its own spectrum. Skip this step if only one direction is analyzed.

Combine the three results for each response quantity with SRSS.

$$
R = \sqrt{R_X^2 + R_Y^2 + R_Z^2}
$$

The alternative is the 100-40-40 rule. Take 100% of one direction plus 40% of each of the other two. Repeat with each direction as the 100% case and keep the largest.

$$
R = \max\begin{cases} |R_X| + 0.4|R_Y| + 0.4|R_Z| \\ 0.4|R_X| + |R_Y| + 0.4|R_Z| \\ 0.4|R_X| + 0.4|R_Y| + |R_Z| \end{cases}
$$

## Step 8 — Use the Results in Design

The combined values are the seismic load effect $E$. RSA gives magnitudes only, so check both $+E$ and $-E$.

Add $E$ to the other loads in the design load combinations required by your code. A simple form is

$$
U = D + L + E
$$

where $D$ is dead load and $L$ is live load. Compare the demand $U$ to the member capacity.

$$
\frac{U}{\phi R_n} \le 1.0
$$

Here $\phi$ is the strength reduction factor and $R_n$ is the nominal capacity. A ratio above 1.0 means the member fails the check.

## Summary of the Process

| Step | What You Compute               | Key Formula                                                                                                  |
| ---- | ------------------------------ | ------------------------------------------------------------------------------------------------------------ |
| 0    | Design spectrum curve          | Given                                                                                                        |
| 1    | Spectral acceleration          | Read$S_{a,n}$ at $T_n$                                                                                   |
| 2    | Peak modal coordinate          | $q_n = \Gamma_n S_{a,n}/\omega_n^2$                                                                        |
| 3    | Modal displacements and forces | $\mathbf{u}_n = \boldsymbol{\phi}_n q_n$, $\mathbf{f}_n = \mathbf{M}\boldsymbol{\phi}_n\Gamma_n S_{a,n}$ |
| 4    | Response quantities per mode   | $V_{b,n} = M_n^* S_{a,n}$, drift, moment, acceleration                                                     |
| 5    | Mass participation check       | $\sum M_n^*/M_{total} \ge 0.90$                                                                            |
| 6    | Modal combination              | SRSS or CQC                                                                                                  |
| 7    | Directional combination        | SRSS or 100-40-40                                                                                            |
| 8    | Design check                   | $U/\phi R_n \le 1.0$                                                                                       |

## Assumptions and Limits

RSA is based on four assumptions.

- The structure responds linearly and elastically.
- The damping is classical, so the modes decouple.
- The input is a smooth design spectrum, not a specific ground motion record.
- The output is a set of peak values and not a time-history.

Peak values from different quantities do not occur at the same instant. Checks that combine them, such as axial force with moment, are therefore conservative. Problems with yielding, impact, sliding, or base isolation need nonlinear time history analysis instead.
