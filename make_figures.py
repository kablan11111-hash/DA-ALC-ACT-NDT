import pandas as pd, matplotlib.pyplot as plt, numpy as np
from pathlib import Path
root=Path(__file__).parent
order=['Static','DQN-Replay','ReAct','Reflexion','DA-ALC']
d=pd.read_csv(root/'data/exp4_adaptive_results.csv'); a=d.groupby('policy')[['avg_reward','avg_throughput','avg_bler']].mean().reindex(order)
print(a); print(d.groupby(['policy','phase'])[['avg_reward','avg_throughput','avg_bler']].mean()); print(d.groupby('policy').avg_bler.apply(lambda x:(x<=.1).sum()))
plt.rcParams.update({'font.size':8,'font.family':'serif','axes.spines.top':False,'axes.spines.right':False})
for col,label,scale in [('avg_reward','Average reward',1),('avg_throughput','Throughput (Mbps)',1),('avg_bler','BLER (%)',100)]:
 fig,ax=plt.subplots(figsize=(3.35,2.05)); p=d.groupby(['policy','phase'])[col].mean().unstack().reindex(order)[['pedestrian','vehicular_shift','blockage_shift']]*scale
 for i,n in enumerate(order): ax.plot(range(3),p.loc[n],marker=['o','s','^','D','P'][i],label=n,linewidth=1.2)
 if col=='avg_bler': ax.axhline(10,ls='--',color='black',lw=.8,label='Target')
 ax.set_xticks(range(3),['Pedestrian','Vehicular','Blockage']); ax.set_ylabel(label); ax.grid(axis='y',alpha=.25); ax.legend(fontsize=6,ncol=2,loc='best'); fig.tight_layout(pad=.6); fig.savefig(root/'figures'/f'{col}.pdf'); plt.close(fig)
