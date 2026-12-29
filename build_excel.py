import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.chart import BarChart,Reference
from openpyxl.formatting.rule import ColorScaleRule
import os
P=os.path.dirname(os.path.abspath(__file__))+'/'
df=pd.read_csv(P+'data/hr_attrition.csv'); n=len(df)
wb=Workbook(); d=wb.active; d.title='Data'
cols=list(df.columns)+['AgeBand','IncomeBand','AttritionFlag']
d.append(cols)
for i,row in enumerate(df.itertuples(index=False),start=2):
    d.append(list(row)+[f'=IF(B{i}<30,"Under 30",IF(B{i}<40,"30-39",IF(B{i}<50,"40-49","50+")))',
      f'=IF(F{i}<4000,"Low (<4k)",IF(F{i}<8000,"Mid (4k-8k)","High (8k+)"))',f'=IF(L{i}="Yes",1,0)'])
H=PatternFill('solid',fgColor='1F4E79')
for c in d[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=H
d.freeze_panes='A2'; d.auto_filter.ref=f'A1:O{n+1}'
for col,w in zip('ABCDEFGHIJKLMNO',[11,6,8,22,20,14,14,10,13,14,16,10,10,13,13]): d.column_dimensions[col].width=w
a=wb.create_sheet('Analysis',0)
a['A1']='HR Attrition Analysis (all values are live formulas on the Data sheet)'; a['A1'].font=Font(bold=True,size=14,color='1F4E79')
R=f'Data!$L$2:$L${n+1}'
def rng(c): return f'Data!${c}$2:${c}${n+1}'
k=[('Total Employees',f'=COUNTA({rng("A")})','0'),('Employees Left',f'=COUNTIF({R},"Yes")','0'),('Attrition Rate',f'=B4/B3','0.0%'),
   ('Avg Monthly Income',f'=AVERAGE({rng("F")})','#,##0'),('Avg Income - Leavers',f'=AVERAGEIFS({rng("F")},{R},"Yes")','#,##0'),('Avg Income - Stayers',f'=AVERAGEIFS({rng("F")},{R},"No")','#,##0')]
for i,(l,f,fm) in enumerate(k,start=3):
    a.cell(i,1,l).font=Font(bold=True); a.cell(i,2,f).number_format=fm
def block(r0,title,col,labels):
    a.cell(r0,1,title).font=Font(bold=True,color='FFFFFF')
    for j,h in enumerate([title,'Headcount','Left','Attrition %']):
        c=a.cell(r0,1+j,h); c.font=Font(bold=True,color='FFFFFF'); c.fill=H
    for i,l in enumerate(labels,start=r0+1):
        a.cell(i,1,l)
        a.cell(i,2,f'=COUNTIF({rng(col)},A{i})'); a.cell(i,3,f'=COUNTIFS({rng(col)},A{i},{R},"Yes")')
        a.cell(i,4,f'=IFERROR(C{i}/B{i},0)').number_format='0.0%'
    a.conditional_formatting.add(f'D{r0+1}:D{r0+len(labels)}',ColorScaleRule(start_type='min',start_color='FFFFFF',end_type='max',end_color='F8696B'))
    ch=BarChart(); ch.type='col'; ch.title=f'Attrition % by {title}'; ch.legend=None
    ch.add_data(Reference(a,min_col=4,min_row=r0,max_row=r0+len(labels)),titles_from_data=True); ch.set_categories(Reference(a,min_col=1,min_row=r0+1,max_row=r0+len(labels)))
    ch.height=6.5; ch.width=12; a.add_chart(ch,f'G{r0}')
    return r0+len(labels)+3
r=11
r=block(r,'Department','D',sorted(df.Department.unique()))
r=block(r,'OverTime','H',['Yes','No'])
r=block(r,'AgeBand','M',['Under 30','30-39','40-49','50+'])
r=block(r,'IncomeBand','N',['Low (<4k)','Mid (4k-8k)','High (8k+)'])
r=block(r,'JobSatisfaction','I',[1,2,3,4])
a.column_dimensions['A'].width=26
for c in 'BCD': a.column_dimensions[c].width=14
wb.save(P+'HR_Attrition_Analysis.xlsx')
