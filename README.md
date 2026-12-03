# Circuit-Level Countermeasures Against Power Side-Channel Leakage

EC601 — Boston University | Berke Yaman Sungur

## Overview

This project evaluates differential CMOS logic as a circuit-level countermeasure against key-dependent power leakage in a one-bit XOR key-addition operation, $Z=P\oplus K$. The target user is an IC designer evaluating the security–hardware-cost trade-off. The study compares three schematic-level implementations: a four-NAND CMOS XOR, a dual-output CMOS XOR with an output inverter, and differential cascode voltage switch logic (DCVSL) with complementary input generation. This is a proof of concept, not a complete encryption engine.

## Main findings

At 1 V with 1 fF on each output, DCVSL reduces the mean current-waveform leakage indicator by **98.12%** relative to dual-output CMOS. The mean transition energy approximately doubles, while mean both-output 50% crossing delay remains comparable. The output-capacitance sweep demonstrates a decreasing but persistent leakage advantage throughout the tested range.

| Metric | Single-output CMOS | Dual-output CMOS | DCVSL |
|---|---:|---:|---:|
| Rising-edge leakage (fC) | 0.660 | 2.350 | 0.0552 |
| Falling-edge leakage (fC) | 1.684 | 1.753 | 0.0220 |
| Mean leakage (fC) | 1.172 | 2.051 | 0.0386 |
| Mean transition energy (fJ) | 1.708 | 2.715 | 5.382 |
| Average power over 20 ns (µW) | 0.174 | 0.278 | 0.547 |
| Mean Z delay (ps) | 84.33 | 90.86 | 92.68 |
| Mean both-output delay (ps) | — | 111.20 | 110.38 |
| Transistor count | 16 | 18 | 14 |

![Current comparison](docs/sprint3/results/rising_current_comparison.png)

![Capacitance mismatch comparison](docs/mismatch/figures/mean_leakage_vs_mismatch.png)

At 10% external load mismatch, the reduction is 90.30%; at 100% mismatch, it is 53.45%, each relative to the dual-output CMOS reference with the same load values.

## Method

Cadence Virtuoso and Spectre are used with nominal FreePDK45 transistor models. For each key value (0 and 1), the public input follows an identical pulse with transitions near 5 and 15 ns. The supply current drawn is the negative of the exported voltage-source PLUS terminal current.

$$L=\int_{t_1}^{t_2}|i_{DD,0}(t)-i_{DD,1}(t)|\,dt$$

The integration windows are 4.9–5.5 ns and 14.9–15.5 ns. Current traces are aligned by piecewise-linear interpolation on the union of their time samples; the absolute integral includes zero crossings. The leakage metric measures waveform distance in coulombs, not recovered secret information. Energy is the signed net supply-current integral times VDD; input-source energy is excluded. Delay uses 50% voltage crossings. Mean leakage weights both input edges equally.

## Reproduce the analysis

Install Python 3 and the dependencies, then run from the repository root:

```bash
python -m pip install -r requirements.txt
python docs/sprint2/analyze_xor.py --data-dir docs/sprint2 --prefix xor --out-dir docs/sprint2
python docs/sprint3/compare.py
python docs/mismatch/analyze_mismatch.py
```

The original ViVA CSV exports are included. Scripts regenerate the numerical tables and figures. Cadence simulation itself requires access to the university's licensed tools and device models; native Cadence cellviews and model files are not included.

## Project documentation

- [Sprint 1 — initial plan](SPRINT1.md) and [presentation](docs/Sprint1_Presentation.pdf)
- [Sprint 2 — baseline](SPRINT2.md) and [presentation](docs/sprint2/EC601_Sprint2_Berke_Yaman_Sungur.pdf)
- [Sprint 3 — DCVSL evaluation and robustness](SPRINT3.md) and [presentation](docs/sprint3/EC601_Sprint3_Berke_Yaman_Sungur.pdf)
- [Mismatch analysis methodology](docs/mismatch/README.md)
- [Final poster (40 × 30 in)](docs/final/EC601_Final_Poster_40x30_Robustness.pdf)

## Limitations

The results are nominal schematic-level simulations, not proof of side-channel immunity. The external capacitance sweep increases one output load while the other stays fixed, so total load changes too. No physical attack validation, transistor mismatch or process-corner analysis, numerical convergence study, or extracted-layout comparison is established by these datasets. Voltage exports for the mismatch sweep are not included, so delay and correctness are not independently verified at every mismatch level. Transistor count is not layout area.

## References

1. P. Kocher, J. Jaffe, and B. Jun, “Differential Power Analysis,” CRYPTO, 1999. [DOI](https://doi.org/10.1007/3-540-48405-1_25).
2. L. G. Heller et al., “Cascode Voltage Switch Logic: A Differential CMOS Logic Family,” ISSCC, 1984. [DOI](https://doi.org/10.1109/ISSCC.1984.1156629).
3. K. Tiri and I. Verbauwhede, “A Logic Level Design Methodology for a Secure DPA Resistant ASIC or FPGA Implementation,” DATE, 2004. [DOI](https://doi.org/10.1109/DATE.2004.1268856).
