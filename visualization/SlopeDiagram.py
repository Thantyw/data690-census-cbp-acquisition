from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
d=pd.read_csv(ROOT/"data/cbp_2018_2023_annual_payroll_selected_states.csv",dtype={"STATE":str})
order=["Delaware","District of Columbia","Maryland","Pennsylvania","Virginia"]
colors={"Delaware":"#1f77b4","District of Columbia":"#ff7f0e","Maryland":"#2ca02c","Pennsylvania":"#d62728","Virginia":"#9467bd"}
assert set(d.NAME)==set(order) and len(d)==5
fig,ax=plt.subplots(figsize=(12.8,7.2))
for name in order:
 r=d[d.NAME==name].iloc[0]; y=[r.PAYANN_2018/1e6,r.PAYANN_2023/1e6]; ch=y[1]-y[0]
 ax.plot([2018,2023],y,marker="o",markersize=8,linewidth=2,color=colors[name],label=f"{name} (+${ch:.1f}B)")
ax.set_title("Annual Payroll by Selected Geography, 2018–2023\nCounty Business Patterns • Total for all sectors • Nominal dollars",fontsize=18,pad=12)
ax.set_ylabel("Annual payroll ($ billions, nominal)",fontsize=14)
ax.set_xticks([2018,2023],["2018","2023"]); ax.set_ylim(0,400)
ax.grid(axis="y",alpha=.25); ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
ax.legend(loc="upper left",bbox_to_anchor=(1.02,1),frameon=True,fontsize=11)
fig.text(.02,.035,"Source: U.S. Census Bureau, County Business Patterns (CBP), 2018 and 2023.",ha="left",fontsize=10)
fig.text(.02,.012,"Note: Annual payroll is shown in nominal dollars; values are not adjusted for inflation.",ha="left",fontsize=10)
fig.subplots_adjust(left=.09,right=.73,top=.84,bottom=.16)
out=ROOT/"results/charts/CBP_SlopeDiagram_2018_2023_AnnualPayroll.png"; out.parent.mkdir(parents=True,exist_ok=True)
fig.savefig(out,dpi=200,bbox_inches="tight"); plt.close(fig)
print("Saved:",out)
