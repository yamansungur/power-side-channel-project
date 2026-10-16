# SPRINT 1

## 1. Mission
For an IC or embedded-hardware designer who needs to reduce information leakage from cryptographic hardware, this project is a circuit-level hardware-security study that evaluates whether a hardware countermeasure can reduce data-dependent power leakage. Unlike an unprotected implementation evaluated mainly through functionality, power, and timing, the protected design will also be evaluated by its side-channel leakage and the hardware cost of reducing it.

## 2. Target User
**Primary user:** TBD

**Role:** IC or embedded-hardware designer working with resource-constrained cryptographic hardware.

**Need:** Decide whether a side-channel countermeasure provides enough leakage reduction to justify its added power, delay, and circuit complexity.

## 3. Top Five User Stories

### Story 1 — Establish the baseline
As the target user, I want an unprotected cryptographic circuit so that I can measure its data-dependent power leakage.

**Acceptance criteria**
- The circuit performs the intended logic correctly.
- The same testbench can run multiple input cases.
- Supply-current traces can be collected for each case.

### Story 2 — Quantify leakage
As the target user, I want a repeatable leakage metric so that I can compare designs quantitatively instead of judging waveforms by eye.

**Acceptance criteria**
- A sensitive intermediate value is defined.
- A leakage metric is defined and computed automatically.
- Re-running the analysis on the same data gives the same result.

### Story 3 — Build a protected version
As the target user, I want a protected implementation of the same logic so that I can compare it fairly with the baseline.

**Acceptance criteria**
- The protected circuit performs the same logical function.
- Baseline and protected designs use the same inputs and operating conditions.
- Supply-current traces are collected for both designs.

### Story 4 — Measure implementation cost
As the target user, I want to know the hardware cost of the protection.

**Acceptance criteria**
- Energy or average power is reported for both designs.
- Propagation delay is reported for both designs.
- Circuit complexity is reported for both designs.

### Story 5 — Show the tradeoff
As the target user, I want one direct security-versus-cost comparison so that I can decide whether the protection is worthwhile.

**Acceptance criteria**
- Leakage results are shown for baseline and protected designs.
- Power/energy, delay, and complexity are shown beside them.
- One final table or figure summarizes the tradeoff.

## 4. Feasibility
The first feasibility experiment is a minimal transistor-level simulation that verifies the ability to:
- run a transient simulation,
- observe supply current,
- export the current trace, and
- reproduce the result from the same setup.

**Current feasibility status:** In progress.

Evidence from the completed feasibility experiment will be stored under `docs/`.

## 5. Tooling
- **Cadence Virtuoso / Spectre:** transistor-level circuit design and transient simulation.
- **Available university PDK/device models:** transistor models for circuit simulation.
- **Python:** post-processing of exported traces.
- **NumPy / Pandas:** numerical and tabular data processing.
- **SciPy:** correlation and statistical calculations.
- **Matplotlib:** leakage and implementation-comparison plots.
- **GitHub:** repository, issues, project board, review, and project documentation.

## 6. Demo Sentence
At the end of two weeks, we will show an unprotected and a protected version of the same small cryptographic logic block working end to end, run both on the same inputs, and produce a side-by-side comparison of power-side-channel leakage, energy/power, and propagation delay.

## 7. Riskiest Assumption and Its Test

### Assumptions

| # | Assumption | Impact if false | Uncertainty |
|---|---|---|---|
| A1 | The available circuit-level simulation flow can produce repeatable data-dependent supply-current traces. | High | High |
| A2 | The unprotected cryptographic block has measurable leakage under the chosen metric. | High | Medium-High |
| A3 | A circuit-level countermeasure can reduce that leakage. | High | Medium-High |
| A4 | The countermeasure overhead can be measured within the course timeline. | Medium | Medium |
| A5 | The leakage-versus-cost comparison is useful to the target user. | High | Medium |

### Riskiest Assumption
The available circuit-level simulation flow can produce repeatable data-dependent supply-current traces.

### First Test
Use the smallest practical CMOS logic circuit, apply several switching conditions, record the supply-current waveform, repeat selected cases, and verify that the measured behavior is repeatable and data dependent.

### Pivot Line
We change direction if the available circuit-level evaluation flow cannot produce repeatable data-dependent leakage from a small baseline block. In that case, the side-channel comparison will move to a higher abstraction level rather than continue with a transistor-level flow that cannot support the evaluation.

## 8. Evaluation with a Baseline

### Baseline
A conventional unprotected CMOS implementation of the same cryptographic function used by the protected design.

### Primary Leakage Metric
A first leakage metric will be the maximum absolute correlation between the simulated supply-current trace and a leakage model based on a sensitive intermediate value:

\[
L = \max_t \left|\mathrm{corr}(i_{DD}(t), \mathrm{HW}(Z))\right|
\]

where:
- \(i_{DD}(t)\) is the simulated supply-current trace,
- \(Z\) is a chosen sensitive intermediate value, and
- \(\mathrm{HW}(Z)\) is its Hamming weight.

### Secondary Metrics
- energy per operation,
- average power,
- propagation delay,
- circuit complexity.

The protected design will be compared against the unprotected baseline under the same input set and operating conditions.

## 9. Related Work
The team will merge 8–10 relevant papers from Project 1 and related reading. Each entry will state:
- what the paper does, and
- what it leaves open for this project.

The final related-work material will be stored under `docs/`.

## 10. Harm
- Simulation results could create false confidence if they are presented as proof of real-chip security.
- An ineffective countermeasure could add power and delay while leaving sensitive hardware vulnerable.
- Leakage-analysis methods used for defense evaluation can also expose weaknesses in unprotected cryptographic hardware.
