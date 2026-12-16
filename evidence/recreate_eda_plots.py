import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path
p=Path(__file__).resolve().parent.parent
df=pd.read_csv(p/'dataset_part_2.csv')
sns.set_theme(style='whitegrid',font_scale=1.15)
for name,x,y,xlabel,ylabel in [('flight_site','FlightNumber','LaunchSite','Flight Number','Launch Site'),('payload_site','PayloadMass','LaunchSite','Payload Mass (kg)','Launch Site'),('flight_orbit','FlightNumber','Orbit','Flight Number','Orbit'),('payload_orbit','PayloadMass','Orbit','Payload Mass (kg)','Orbit')]:
 fig,ax=plt.subplots(figsize=(13,3.7))
 sns.stripplot(df,x=x,y=y,hue='Class',hue_order=[0,1],jitter=False,size=5,alpha=.85,ax=ax,palette=['#3478B8','#D88832'])
 ax.set_xlabel(xlabel);ax.set_ylabel(ylabel)
 ax.legend(title='Class',loc='upper left',bbox_to_anchor=(1.01,1),frameon=False)
 fig.tight_layout()
 fig.savefig(p/'evidence'/f'eda_{name}_report.png',dpi=145,facecolor='white',bbox_inches='tight')
 plt.close(fig)
