# Sprint 2 — Conventional CMOS baseline

## Objective

Establish a functioning one-bit XOR key-addition circuit and a repeatable numerical baseline for evaluating key-dependent current leakage. The project scope is narrowed from a general cryptographic hardware block to $Z=P\oplus K$.

## Implementation and verification

The `xor2` cell consists of four CMOS NAND gates. The 16-transistor design was verified with all four input combinations in a 20 ns transient simulation.

![Four-NAND XOR](docs/sprint2/xor2schematic.png)

![Truth-table simulation](docs/sprint2/xor2truthtabletransient.png)

The leakage testbench uses a 1 V supply, 1 fF load, a 0–1 V public-input pulse (5 ns delay, 10 ns width, 20 ns period, 10 ps rise/fall times) and a constant key of 0 or 1. The supply current and P and Z voltages are exported. The waveform-distance metric replaces the preliminary correlation idea in the Sprint 1 plan.

## Results

| Metric | K=0 | K=1 |
|---|---:|---:|
| Rising energy (fJ) | 1.548 | 1.673 |
| Falling energy (fJ) | 1.023 | 2.588 |
| Rising delay (ps) | 61.50 | 111.38 |
| Falling delay (ps) | 63.89 | 100.55 |
| Average power (µW) | 0.130 | 0.218 |

Rising leakage: 0.660 fC; falling leakage: 1.684 fC. The falling-edge metric is approximately 2.55 times the rising-edge metric.

![Rising-edge current](docs/sprint2/xor_rising_current.png)

![Falling-edge current](docs/sprint2/xor_falling_current.png)

## Deliverables and outcome

The baseline circuit, functional verification, trace export, leakage indicator, and energy/delay characterization are complete. The next sprint evaluates DCVSL and a conventional dual-output reference with equal external loads.

- [Raw waveforms, analysis script and plots](docs/sprint2/)
- [Numerical results](docs/sprint2/xor_results.csv)
- [Sprint 2 presentation](docs/sprint2/EC601_Sprint2_Berke_Yaman_Sungur.pdf)
