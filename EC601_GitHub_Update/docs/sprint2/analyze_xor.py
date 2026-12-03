"""Analyze two key-conditioned Spectre/ViVA transient exports.
Usage: python analyze_xor.py --data-dir . --prefix xor --out-dir results
CSV names: <prefix>_current_K{0,1}.csv, <prefix>_voltage_{P,Z}_K{0,1}.csv
Columns: time (s), current (A) or voltage (V). Current is VDD-source PLUS terminal.
"""
import argparse
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def read_wave(path):
    a = np.loadtxt(path, delimiter=',', skiprows=1, ndmin=2)
    if a.shape[1] != 2 or not np.all(np.isfinite(a)) or not np.all(np.diff(a[:, 0]) > 0):
        raise ValueError(f'Expected two finite columns with strictly increasing time: {path}')
    return a[:, 0], a[:, 1]


def grid(waves, lo, hi):
    # Union of original sample times + exact integration boundaries.
    for t, _ in waves:
        if lo < t[0] or hi > t[-1]:
            raise ValueError('Measurement window outside exported time range')
    return np.unique(np.concatenate([[lo, hi]] + [t[(t > lo) & (t < hi)] for t, _ in waves]))


def integral(t, y):
    return np.sum(np.diff(t) * (y[:-1] + y[1:]) / 2)


def abs_integral(t, y):
    # Exact integral of |piecewise-linear difference|, including zero crossings.
    a, b, dt = y[:-1], y[1:], np.diff(t)
    areas = dt * (np.abs(a) + np.abs(b)) / 2
    cross = a * b < 0
    aa, bb = np.abs(a[cross]), np.abs(b[cross])
    areas[cross] = dt[cross] * (aa**2 + bb**2) / (2 * (aa + bb))
    return np.sum(areas)


def crossing(wave, lo, hi, level, rising):
    t, y = wave
    g = grid([wave], lo, hi)
    v = np.interp(g, t, y)
    idx = np.where((v[:-1] < level) & (v[1:] >= level) if rising else (v[:-1] > level) & (v[1:] <= level))[0]
    if len(idx) != 1:
        raise ValueError(f'Expected exactly one crossing; got {len(idx)} in {lo:g}–{hi:g} s')
    j = idx[0]
    return g[j] + (level-v[j])*(g[j+1]-g[j])/(v[j+1]-v[j])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--data-dir', type=Path, default=Path('.'))
    p.add_argument('--prefix', default='xor')
    p.add_argument('--out-dir', type=Path, default=Path('results'))
    p.add_argument('--vdd', type=float, default=1.0)
    p.add_argument('--transistors', type=int, default=16)
    args = p.parse_args()
    out = args.out_dir
    out.mkdir(parents=True, exist_ok=True)
    def load(s, k): return read_wave(args.data_dir / f'{args.prefix}_{s}_K{k}.csv')
    current = [load('current', k) for k in (0, 1)]
    current = [(t, -i) for t, i in current]  # positive current drawn from supply
    pv = [load('voltage_P', k) for k in (0, 1)]
    zv = [load('voltage_Z', k) for k in (0, 1)]
    edges = [('rising', 4.9e-9, 5.5e-9, True), ('falling', 14.9e-9, 15.5e-9, False)]
    rows = []
    def save(fig, name):
        for ext in ('png', 'pdf', 'svg'):
            fig.savefig(out/f'{name}.{ext}', dpi=300, bbox_inches='tight')
        plt.close(fig)
    def row(metric, edge, k, value, unit):
        rows.append(dict(metric=metric, input_edge=edge, key=k, value=f'{value:.9g}', unit=unit))
    for name, lo, hi, rise in edges:
        t = grid(current, lo, hi)
        i0, i1 = [np.interp(t, *w) for w in current]
        L = abs_integral(t, i0-i1)*1e15
        row('leakage_indicator', name, '0 vs 1', L, 'fC')
        for k, y in enumerate((i0, i1)):
            E = args.vdd*integral(t, y)
            row('net_supply_energy', name, k, E*1e15, 'fJ')
            row('window_average_power', name, k, E/(hi-lo)*1e6, 'uW')
            ti = crossing(pv[k], lo, hi, args.vdd/2, rise)
            to = crossing(zv[k], lo, hi, args.vdd/2, rise if k==0 else not rise)
            row('propagation_delay', name, k, (to-ti)*1e12, 'ps')
        # Use actual sample times, not a uniform resampling or smoothing.
        fig, ax = plt.subplots(figsize=(7.6, 3.9), layout='constrained')
        for k, y in enumerate((i0, i1)):
            ax.plot(t*1e9, y*1e6, linewidth=1.8, label=f'K = {k}')
        ax.set(xlabel='Time (ns)', ylabel='Supply current drawn (µA)', title=f'{name.capitalize()} plaintext edge | {args.prefix.upper()}')
        ax.legend(frameon=False); ax.grid(alpha=.22)
        ax.text(.98,.94,f'Leakage indicator = {L:.3f} fC', transform=ax.transAxes, ha='right', va='top', fontsize=10)
        save(fig, f'{args.prefix}_{name}_current')
    for k, w in enumerate(current):
        t = grid([w], 0, 20e-9)
        E = args.vdd * integral(t, np.interp(t,*w))
        row('full_run_average_power', '0–20 ns', k, E/20e-9*1e6, 'uW')
        delays=[float(r['value']) for r in rows if r['metric']=='propagation_delay' and r['key']==k]
        row('mean_propagation_delay','both',k,np.mean(delays),'ps')
    row('transistor_count','both','both',args.transistors,'transistors')
    with (out/f'{args.prefix}_results.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f,fieldnames=['metric','input_edge','key','value','unit']); writer.writeheader(); writer.writerows(rows)
    for r in rows: print(f"{r['metric']:25s} {r['input_edge']:10s} K={str(r['key']):6s} {r['value']:>12s} {r['unit']}")

if __name__=='__main__': main()
