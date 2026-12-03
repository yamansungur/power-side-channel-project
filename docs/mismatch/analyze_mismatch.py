"""Reproduce the capacitance mismatch analysis (numpy, matplotlib)."""
from pathlib import Path
import csv, re
import numpy as np
import matplotlib.pyplot as plt
from analyze_xor import read_wave, grid, integral, abs_integral
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'figures'; OUT.mkdir(exist_ok=True)
CAPS=[('1p00',0),('1p05',5),('1p10',10),('1p20',20),('1p50',50),('2p00',100)]
EDGES=[('rising',4.9e-9,5.5e-9,5e-9),('falling',14.9e-9,15.5e-9,15e-9)]
DESIGNS={'cmos':'Dual-output CMOS','dcvsl':'DCVSL'}
rows=[]; curves={}
for d,label in DESIGNS.items():
 for cap,m in CAPS:
  ws=[]
  for k in (0,1):
   p=ROOT/'data'/f'{d}_C{cap}_K{k}.csv'
   header=p.read_text().splitlines()[0]
   tags=re.findall(r'key=(\d+),Cload=([\deE.+-]+)',header)
   assert tags and all(int(kk)==k and np.isclose(float(cc),(1+m/100)*1e-15,atol=0,rtol=1e-9) for kk,cc in tags), (p,header)
   t,v=read_wave(p); assert t[0]==0 and t[-1]>=20e-9-1e-20
   ws.append((t,-v))
  row=dict(design=label,mismatch_pct=m,C_Zbar_fF=1+m/100)
  es=[]
  for edge,lo,hi,ref in EDGES:
   g=grid(ws,lo,hi); i0,i1=[np.interp(g,*w) for w in ws]
   L=abs_integral(g,i0-i1)*1e15
   row[edge+'_leakage_fC']=L
   for k,i in enumerate((i0,i1)):
    E=integral(g,i)*1e15; es.append(E); row[f'{edge}_energy_K{k}_fJ']=E
   curves[d,m,edge]=(g,i0,i1,L)
  row['mean_leakage_fC']=(row['rising_leakage_fC']+row['falling_leakage_fC'])/2
  row['mean_transition_energy_fJ']=np.mean(es)
  row['mean_average_power_uW']=np.mean([integral(t,y)/20e-9*1e6 for t,y in ws])
  rows.append(row)
for row in rows:
 if row['design']=='DCVSL':
  c=next(r for r in rows if r['design']=='Dual-output CMOS' and r['mismatch_pct']==row['mismatch_pct'])
  for edge in ('rising','falling','mean'):
   row[edge+'_reduction_pct']=100*(1-row[edge+'_leakage_fC']/c[edge+'_leakage_fC'])
fields=list(dict.fromkeys(k for r in rows for k in r))
with (ROOT/'mismatch_results.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
for r in rows: print(r['design'],r['mismatch_pct'],*[round(r[k],5) for k in ['rising_leakage_fC','falling_leakage_fC','mean_leakage_fC','mean_transition_energy_fJ']],round(r.get('mean_reduction_pct',0),3))
plt.rcParams.update({'font.size':12,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
def save(fig,name):
 for ext in ['png','pdf','svg']: fig.savefig(OUT/f'{name}.{ext}',dpi=250,bbox_inches='tight')
 plt.close(fig)
fig,ax=plt.subplots(figsize=(8,4.5),layout='constrained')
for d,label in DESIGNS.items():
 rr=[r for r in rows if r['design']==label]
 ax.plot([r['mismatch_pct'] for r in rr],[r['mean_leakage_fC'] for r in rr],marker='o',lw=2,label=label)
ax.set(xlabel='Output capacitance mismatch (%)',ylabel='Mean leakage indicator (fC)',xticks=[0,10,20,50,100],ylim=(0,None)); ax.grid(alpha=.2); ax.legend(frameon=False); save(fig,'mean_leakage_vs_mismatch')
fig,axs=plt.subplots(1,2,figsize=(10,4.2),sharey=True,layout='constrained')
for ax,(edge,*_) in zip(axs,EDGES):
 for d,label in DESIGNS.items():
  rr=[r for r in rows if r['design']==label]
  ax.plot([r['mismatch_pct'] for r in rr],[r[edge+'_leakage_fC'] for r in rr],marker='o',lw=2,label=label)
 ax.set(title=edge.capitalize()+' input edge',xlabel='Capacitance mismatch (%)',xticks=[0,10,20,50,100],ylim=(0,None)); ax.grid(alpha=.2)
axs[0].set_ylabel('Leakage indicator (fC)'); axs[0].legend(frameon=False); save(fig,'edge_leakage_vs_mismatch')
fig,ax=plt.subplots(figsize=(8,4.5),layout='constrained'); rr=[r for r in rows if r['design']=='DCVSL']
for edge in ['rising','falling','mean']:
 ax.plot([r['mismatch_pct'] for r in rr],[r[edge+'_reduction_pct'] for r in rr],marker='o',lw=2,label=edge.capitalize())
ax.set(xlabel='Output capacitance mismatch (%)',ylabel='Leakage reduction vs dual CMOS (%)',xticks=[0,10,20,50,100]); ax.grid(alpha=.2); ax.legend(frameon=False); save(fig,'leakage_reduction_vs_mismatch')
for edge,lo,hi,ref in EDGES:
 fig,axs=plt.subplots(2,2,figsize=(10,6),sharex=True,sharey=True,layout='constrained')
 for ax,(d,m) in zip(axs.flat,[(d,m) for d in DESIGNS for m in [0,100]]):
  t,i0,i1,L=curves[d,m,edge]
  ax.plot((t-ref)*1e12,i0*1e6,label='K=0',lw=1.8); ax.plot((t-ref)*1e12,i1*1e6,label='K=1',ls='--',lw=1.6)
  ax.set(title=f'{DESIGNS[d]} | {m}% mismatch | L={L:.3f} fC'); ax.grid(alpha=.2)
 axs[0,0].legend(frameon=False); fig.supxlabel('Time relative to nominal edge (ps)'); fig.supylabel('Supply current drawn (µA)'); save(fig,edge+'_matched_vs_mismatched')
