# Circuit-Level Countermeasures Against Power Side-Channel Leakage

## Project Overview
This project studies whether a circuit-level hardware countermeasure can reduce data-dependent power side-channel leakage in a small cryptographic hardware block, and what power, delay, and circuit-complexity cost is introduced by that protection.

The project compares:
- an unprotected baseline implementation, and
- a protected implementation of the same cryptographic function.

The final evaluation will consider leakage, energy/power, propagation delay, and circuit complexity.

## Current Status
The project is in the validation and planning phase. The first technical milestone is to verify that the available circuit-level simulation flow can produce repeatable supply-current traces suitable for leakage analysis.

## Repository Structure
- `README.md` — project overview and execution information
- `SPRINT1.md` — current sprint plan and research validation
- `TEAM.md` — team roles and communication information
- `requirements.txt` — Python analysis dependencies
- `docs/` — project evidence and documentation added during the sprint

## Analysis Environment
The planned trace-analysis environment uses Python with NumPy, Pandas, SciPy, and Matplotlib.

Install the analysis dependencies with:

```bash
pip install -r requirements.txt
```

Circuit-design and simulation setup will be documented once the feasibility experiment is completed.
