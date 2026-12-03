"""Compare all three XOR implementations using original ViVA sample times.
Run: python compare.py (requires numpy, matplotlib).
"""
from pathlib import Path
import csv
import numpy as np
import matplotlib.pyplot as plt
from analyze_xor import read_wave, grid, integral, abs_integral, crossing
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'results'; OUT.mkdir(exist_ok=True)
DESIGNS=[('xor','Single-output CMOS',16),('cmos_dual','Dual-output CMOS',18),('dcvsl','DCVSL',14)]
EDGES=[('rising',4.9e-9,5.5e-9,True,5e-9),('falling',14.9e-9,15.5e-9,False,15e-9)]
rows=[]; summaries=[]; curves={}; differences={}
for prefix,label,count in DESIGNS:
    def load(signal,k): return read_wave(ROOT/'data'/f'{prefix}_{signal}_K{k}.csv')
    current=[(t,-v) for t,v in [load('current',k) for k in (0,1)]]
    outputs=['Z'] if prefix=='xor' else ['Z','Zbar']
    delays=[]; ready=[]; energies=[]; powers=[]; leaks=[]
    for edge,lo,hi,rise,ref in EDGES:
        g=grid(current,lo,hi); i0,i1=[np.interp(g,*w) for w in current]
        L=abs_integral(g,i0-i1)*1e15; leaks.append(L)
        curves[prefix,edge]=(g,i0,i1,L)
        differences[prefix,edge]=(g,i0-i1)
        for k,i in enumerate([i0,i1]):
            E=integral(g,i)*1e15; energies.append(E)
            ti=crossing(load('voltage_P',k),lo,hi,.5,rise)
            d={}
            for s in outputs:
                out_rise=(rise if k==0 else not rise) if s=='Z' else (not rise if k==0 else rise)
                wave=load('voltage_'+s,k)
                d[s]=(crossing(wave,lo,hi,.5,out_rise)-ti)*1e12
                # Validate settled levels before and after edge.
                v0,v1=np.interp([lo,hi],*wave)
                assert (v0<.1 and v1>.9) if out_rise else (v0>.9 and v1<.1), (prefix,edge,k,s,v0,v1)
            delays.append(d['Z']); ready.append(max(d.values()))
            rows.append(dict(design=label,input_edge=edge,key=k,leakage_fC=L,energy_fJ=E,peak_drawn_uA=max(i)*1e6,delay_Z_ps=d['Z'],delay_Zbar_ps=d.get('Zbar',''),both_outputs_ready_ps=max(d.values())))
    for w in current:
        g=grid([w],0,20e-9); powers.append(integral(g,np.interp(g,*w))/20e-9*1e6)
    summaries.append(dict(design=label,transistors=count,rising_leakage_fC=leaks[0],falling_leakage_fC=leaks[1],mean_leakage_fC=np.mean(leaks),mean_transition_energy_fJ=np.mean(energies),mean_Z_delay_ps=np.mean(delays),mean_output_ready_ps=np.mean(ready),worst_output_ready_ps=max(ready),average_power_K0_uW=powers[0],average_power_K1_uW=powers[1],mean_average_power_uW=np.mean(powers)))
for name,records in [('transition_results',rows),('summary',summaries)]:
    with (OUT/f'{name}.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=records[0]); writer.writeheader(); writer.writerows(records)
    for r in records: print(r)

def save(fig,name):
    for ext in ['png','pdf','svg']: fig.savefig(OUT/f'{name}.{ext}',dpi=220,bbox_inches='tight')
    plt.close(fig)
for edge,lo,hi,rise,ref in EDGES:
    fig,axes=plt.subplots(1,3,figsize=(12,3.6),sharex=True,sharey=True,layout='constrained')
    for ax,(prefix,label,_) in zip(axes,DESIGNS):
        t,i0,i1,L=curves[prefix,edge]
        ax.plot((t-ref)*1e12,i0*1e6,label='K = 0',lw=1.8)
        ax.plot((t-ref)*1e12,i1*1e6,label='K = 1',lw=1.5,ls='--')
        ax.set(title=f'{label}\nL = {L:.4g} fC',xlabel='Time relative to edge (ps)'); ax.grid(alpha=.2); ax.axhline(0,lw=.6,color='0.6')
    axes[0].set_ylabel('Supply current drawn (µA)'); axes[0].legend(frameon=False)
    fig.suptitle(f'{edge.capitalize()} plaintext transition — matched time and current scales')
    save(fig,f'{edge}_current_comparison')
    fig,ax=plt.subplots(figsize=(8,3.8),layout='constrained')
    for prefix,label,_ in DESIGNS:
        t,y=differences[prefix,edge]; ax.plot((t-ref)*1e12,y*1e6,label=label)
    ax.set(xlabel='Time relative to edge (ps)',ylabel='Current difference (µA)',title=f'{edge.capitalize()} edge: I(K=0) − I(K=1)'); ax.grid(alpha=.2); ax.legend(frameon=False)
    save(fig,f'{edge}_current_difference')
fig,ax=plt.subplots(figsize=(8,4.4),layout='constrained')
x=np.arange(3); w=.32
for j,edge in enumerate(['rising','falling']):
    vals=[r[f'{edge}_leakage_fC'] for r in summaries]; bars=ax.bar(x+(j-.5)*w,vals,w,label=edge.capitalize()); ax.bar_label(bars,labels=[f'{v:.4g}' for v in vals],padding=3,fontsize=9)
ax.set_xticks(x,[d[1] for d in DESIGNS]); ax.set_ylabel('Leakage indicator (fC)'); ax.set_title('Key-dependent current difference'); ax.legend(frameon=False); ax.set_ylim(0,max(max(r['falling_leakage_fC'],r['rising_leakage_fC']) for r in summaries)*1.25); ax.grid(axis='y',alpha=.2)
save(fig,'leakage_comparison')
