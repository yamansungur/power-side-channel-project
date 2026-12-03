# EC601 Sprint 3 — XOR comparison

Run `python -m pip install numpy matplotlib` and `python compare.py` from this folder. Original ViVA CSV files are in `data/`. Generated figures and numerical results are in `results/`.

## Methods
- VDD = 1 V; positive drawn current = negative VDD source PLUS current.
- Rising window 4.9–5.5 ns; falling window 14.9–15.5 ns. Integrate the absolute difference of piecewise-linear interpolants over the union of time samples, including zero crossings.
- Net supply energy is VDD times the signed integral of drawn current; average power is calculated over the full 20 ns simulation (not only edge windows). Input source energy is excluded. Means weight keys and input edges equally where applicable.
- Delay is measured at 0.5 V crossings. Output-ready delay is the later crossing of Z and Zbar for dual-output designs (Z only for single-output CMOS), not a full settling-time measure.
- Primary comparison: dual-output CMOS vs DCVSL, both with 1 fF on each output. Includes the complementary-output inverter or two input inverters respectively. Transistor counts are based on schematic topology, not extracted layout area.
- Data are nominal schematic-level simulations. No process/mismatch, layout parasitics, attack success, or simulation-convergence claims are established. Residual small differences may be affected by adaptive simulation time steps and tolerance; verify with tighter transient settings before claiming a precise leakage floor.
