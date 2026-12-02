"""Figure-only excerpt from the supplied prepare_handoff_assets.py.
The export() and build_figures() function bodies are preserved unchanged.
The analysis-validation workflow is omitted because its raw inputs were not supplied.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = Path(__file__).resolve().parent
FIG = HERE / "outputs"

def export(fig, stem):
 for extension in ('png','svg','eps'):
  fig.savefig(FIG/'current'/f'{stem}.{extension}',dpi=300,bbox_inches='tight')
 fig.savefig(FIG/'current'/f'{stem}.tiff',dpi=1200,bbox_inches='tight',pil_kwargs={'compression':'tiff_lzw'})
 plt.close(fig)

def build_figures(inputs):
 plt.rcParams.update({'font.family':'sans-serif','font.sans-serif':['Arial','Helvetica','DejaVu Sans'],'font.size':10,'svg.fonttype':'none'})
 fig,ax=plt.subplots(figsize=(7,4))
 for key,label in [('publication','Publication before business exit'),('exit_first','Business exit first')]:
  c=inputs['curves'][key];ax.step(c['years'],c['percent'],where='post',label=label)
 ax.set(xlabel='Years since first observed institutional financing',ylabel='Cumulative incidence (%)',xlim=(0,10),ylim=(0,100))
 ax.legend(frameon=False);fig.tight_layout();export(fig,'Figure1_publication_business_exit_current')
 fig,ax=plt.subplots(figsize=(7,4))
 levels=inputs['primary']['baseline_levels'];counts=[levels.get(str(i),0) for i in range(5)]
 bars=ax.bar(range(5),counts,color='#386a9c')
 ax.set(xticks=range(5),xticklabels=['0: None\nlocated','1: Technical\nfeasibility','2: Noncomparative\noutcomes','3: Comparative\nobservational','4: Randomized'],ylabel='Companies (n)',ylim=(0,124))
 for bar,n in zip(bars,counts): ax.text(bar.get_x()+bar.get_width()/2,n+2,f'{n} ({100*n/124:.1f}%)',ha='center',fontsize=9)
 fig.tight_layout();export(fig,'Figure2_baseline_evidence_current')
 fig,ax=plt.subplots(figsize=(7,6));ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
 boxes=[('Screened companies: 1,871',.89),('Scope-included companies: 271',.73),('639 core financing rounds at 214 companies',.57),('Original first-institutional-financing cohort: 127 companies',.41),('Mapped eligible cohort: 124 companies\n1 outside scope; 2 unresolved products (unscored)',.23),('Baseline level 0: 112 companies\n12 companies with prior qualifying publication',.05)]
 for i,(text,y) in enumerate(boxes):
  ax.text(.5,y,text,ha='center',va='center',fontsize=10,bbox={'boxstyle':'round,pad=0.5','facecolor':'white','edgecolor':'#386a9c'})
  if i<len(boxes)-1: ax.annotate('',xy=(.5,boxes[i+1][1]+.05),xytext=(.5,y-.045),arrowprops={'arrowstyle':'->','color':'#555555'})
 fig.tight_layout();export(fig,'Figure3_company_flow_current')
