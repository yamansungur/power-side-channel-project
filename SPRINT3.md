# Sprint 3 — DCVSL evaluation

## Objective

Evaluate differential logic against the conventional baseline and quantify the leakage–energy–delay trade-off under matched external output loading.

## Implementations

The DCVSL core uses two cross-coupled PMOS devices and eight NMOS devices in complementary XOR/XNOR pull-down networks. Two input inverters generate the complementary input signals. The complete implementation contains 14 transistors. The conventional dual-output reference adds an output inverter to the 16-transistor XOR, for 18 transistors. Both circuits drive 1 fF on each output and use a common 1 V supply including their respective inverters.

![DCVSL schematic](docs/sprint3/dcvsl_schematic.png)

![Functional verification](docs/sprint3/dcvsl_transient.png)

![Dual-output CMOS testbench](docs/sprint3/cmos_dual_output_testbench.png)

## Nominal comparison

![Rising-edge comparison](docs/sprint3/results/rising_current_comparison.png)

![Falling-edge comparison](docs/sprint3/results/falling_current_comparison.png)

Relative to dual-output CMOS, DCVSL reduces rising-edge leakage by 97.65% and falling-edge leakage by 98.75%; the mean reduction is 98.12%. Mean transition energy increases from 2.715 to 5.382 fJ. Mean both-output crossing delay changes from 111.20 to 110.38 ps. The results support a leakage–energy trade-off, not an established attack-resistance guarantee.

## Robustness extension — external capacitance mismatch

For each architecture, the Z load stays at 1 fF while the Zbar load takes 1, 1.05, 1.1, 1.2, 1.5 and 2 fF. Two constant-key simulations per load and architecture yield 24 current traces. Mismatch is $(C_{Zbar}-C_Z)/C_Z$ expressed as a percentage.

![Leakage versus mismatch](docs/mismatch/figures/mean_leakage_vs_mismatch.png)

| Mismatch | Dual CMOS mean L (fC) | DCVSL mean L (fC) | Reduction |
|---:|---:|---:|---:|
| 0% | 2.0512 | 0.0386 | 98.12% |
| 5% | 2.0750 | 0.1208 | 94.18% |
| 10% | 2.1115 | 0.2049 | 90.30% |
| 20% | 2.1584 | 0.2945 | 86.36% |
| 50% | 2.3248 | 0.6280 | 72.99% |
| 100% | 2.6318 | 1.2252 | 53.45% |

DCVSL retains a measured advantage at every tested load imbalance, although increasing asymmetry degrades its current balancing. The sweep varies external load in one direction and does not establish robustness to device mismatch or layout parasitics. No convergence or physical attack study is included.

## Deliverables

- [Nominal analysis data and scripts](docs/sprint3/)
- [Nominal summary](docs/sprint3/results/summary.csv) and [per-transition results](docs/sprint3/results/transition_results.csv)
- [Mismatch analysis](docs/mismatch/) and [numerical results](docs/mismatch/mismatch_results.csv)
- [Sprint 3 presentation](docs/sprint3/EC601_Sprint3_Berke_Yaman_Sungur.pdf)
- [Final poster](docs/final/EC601_Final_Poster_40x30_Robustness.pdf)

The five original technical user stories are addressed by the baseline, repeatable analysis, DCVSL implementation, hardware-cost measurements and side-by-side comparison. The capacitance sweep extends the comparison to nonideal external loading.
