"""Generate a standalone Power BI-inspired dashboard prototype from the cleaned CSV."""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import json,re
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'outputs';OUT.mkdir(exist_ok=True)
df=pd.read_csv(OUT/'cleaned_expenses.csv')
months=sorted(df.Month.unique());labels=[pd.Period(m).strftime('%b %Y') for m in months]
cats=df.groupby('Category').Amount.sum().sort_values(ascending=False)
payments=df.groupby('Payment_Method').Amount.sum().sort_values()
monthly=df.groupby('Month').Amount.sum().reindex(months,fill_value=0)
net=df.Amount.sum();gross=df.loc[df.Amount>0,'Amount'].sum();refund=-df.loc[df.Amount<0,'Amount'].sum()
assert round(net,2)==81708.17 and len(df)==146 and sum(monthly>15000)==2
palette=['#147d92','#3b9e93','#93c5d0','#646db0','#d7a647','#a0aebd','#5e797d']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
fig=plt.figure(figsize=(14,8.5),facecolor='#f1f4f7')
fig.text(.035,.943,'Personal Expense & Budget Dashboard',fontsize=25,weight='bold',color='#142c42')
fig.text(.035,.908,'POWER BI DESIGN PROTOTYPE  /  JAN–JUN 2026  /  SYNTHETIC DATA',fontsize=10,color='#52677b')
fig.text(.965,.915,'All months  ·  All categories  ·  All payment methods',ha='right',fontsize=9,color='#52677b')
def card(x,w,label,val,note):
 p=FancyBboxPatch((x,.765),w,.117,boxstyle='round,pad=0.008,rounding_size=.012',transform=fig.transFigure,facecolor='white',edgecolor='#dce4ec',linewidth=.8)
 fig.add_artist(p);fig.text(x+.012,.855,label,fontsize=10,color='#536b7a');fig.text(x+.012,.809,val,fontsize=20,weight='bold',color='#142c42');fig.text(x+.012,.783,note,fontsize=8.7,color='#536b7a')
w=.174
for i,(label,val,note) in enumerate([('Net expenditure',f'₹{net:,.2f}','After refunds'),('Gross expenditure',f'₹{gross:,.2f}','Positive transactions'),('Refunds',f'₹{refund:,.2f}','5 refund records'),('Transactions',f'{len(df)}','After cleaning'),('Budget variance',f'−₹{90000-net:,.2f}','Under six-month budget')]):card(.035+i*.189,w,label,val,note)
def panel(x,y,w,h,title):
 p=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.008,rounding_size=.012',transform=fig.transFigure,facecolor='white',edgecolor='#dce4ec',linewidth=.8,zorder=0);fig.add_artist(p);fig.text(x+.015,y+h-.034,title,fontsize=13,weight='bold',color='#142c42')
panel(.035,.35,.58,.38,'Monthly expenditure vs. ₹15,000 budget')
ax=fig.add_axes([.087,.40,.495,.255],facecolor='white');ax.set_zorder(1);ax.spines[['left','bottom']].set_color('#b7c4d0');ax.grid(axis='y',color='#e3e9ef');ax.set_axisbelow(True)
colors=['#d26b55' if a>15000 else '#278f92' for a in monthly]
bars=ax.bar(np.arange(6),monthly,color=colors,width=.55);ax.axhline(15000,color='#34495e',linestyle='--',linewidth=1.5)
ax.set_xticks(np.arange(6),[x[:3] for x in labels]);ax.set_ylim(0,30000);ax.set_yticks([0,10000,20000,30000],['₹0','₹10k','₹20k','₹30k']);ax.tick_params(length=0,labelsize=10)
for b,v in zip(bars,monthly):ax.text(b.get_x()+b.get_width()/2,v+650,f'{v:,.0f}',ha='center',fontsize=9,color='#23394f',weight='bold')
fig.text(.086,.365,'Teal: within budget    Coral: over budget    Dashed line: monthly budget',fontsize=9,color='#536b7a')
panel(.645,.35,.32,.38,'Expenditure by category')
a=fig.add_axes([.655,.40,.16,.24],facecolor='white');a.set_zorder(1)
a.pie(cats.values,colors=palette,wedgeprops={'width':.38,'edgecolor':'white'});a.text(0,0,'₹81.7k\nNET',ha='center',va='center',fontsize=11,weight='bold',color='#142c42')
for i,(cat,val) in enumerate(cats.items()):
 yy=.642-i*.032;fig.text(.818,yy,'●',color=palette[i],fontsize=10);fig.text(.83,yy,cat,fontsize=8.5,color='#304a5c');fig.text(.951,yy,f'{val/net:.1%}',fontsize=8.5,ha='right',weight='bold',color='#304a5c')
panel(.035,.065,.58,.25,'Monthly expenditure trend')
a=fig.add_axes([.087,.115,.495,.13],facecolor='white');a.set_zorder(1);a.plot(np.arange(6),monthly,color='#147d92',marker='o',linewidth=2.4);a.fill_between(np.arange(6),monthly,alpha=.12,color='#147d92');a.set_xticks(np.arange(6),[x[:3] for x in labels]);a.set_yticks([0,15000,30000],['₹0','₹15k','₹30k']);a.set_ylim(0,30000);a.grid(axis='y',color='#e3e9ef');a.tick_params(length=0,labelsize=9);a.spines[['left','bottom']].set_color('#b7c4d0')
panel(.645,.065,.32,.25,'Budget adherence')
fig.text(.664,.212,'2 of 6 months',fontsize=22,weight='bold',color='#d26b55');fig.text(.664,.183,'exceeded the monthly budget',fontsize=9,color='#52677b')
fig.text(.664,.144,'Mar 2026',weight='bold',fontsize=10,color='#142c42');fig.text(.946,.144,'₹11,863 over',ha='right',fontsize=10,color='#d26b55');fig.text(.664,.105,'May 2026',weight='bold',fontsize=10,color='#142c42');fig.text(.946,.105,'₹2,701 over',ha='right',fontsize=10,color='#d26b55')
fig.text(.035,.022,'Static preview of the companion interactive HTML dashboard. Not a native Power BI export.',fontsize=9,color='#52677b')
fig.savefig(OUT/'power_bi_dashboard_preview.png',dpi=180,facecolor=fig.get_facecolor());plt.close(fig)
# Reuse the bundled, offline Plotly.js from the original standalone HTML.
html=(OUT/'monthly_trend.html').read_text()
scripts=re.findall(r'<script[^>]*>(.*?)</script>',html,flags=re.S|re.I)
plotly=max(scripts,key=len);assert len(plotly)>1000000 and 'Plotly' in plotly
records=df[['Month','Category','Payment_Method','Amount']].to_dict('records')
template=ROOT/'documentation'/'dashboard_template.html'
source=template.read_text().replace('/*__PLOTLY__*/',plotly).replace('/*__DATA__*/',json.dumps(records)).replace('/*__MONTHS__*/',json.dumps(months))
(OUT/'power_bi_dashboard.html').write_text(source)
print('Dashboard generated from',len(df),'transactions. Net:',round(net,2))
