import pandas as pd, os
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill
from openpyxl.chart import BarChart,LineChart,Reference
from openpyxl.formatting.rule import ColorScaleRule
os.chdir(os.path.dirname(os.path.abspath(__file__)))
df=pd.read_csv('data/itsm_incidents.csv',parse_dates=['opened_at','resolved_at']); n=len(df)
wb=Workbook(); d=wb.active; d.title='Data'
d.append(list(df.columns)+['ResolutionHrs','SLAMet','OpenedMonth'])
for i,r in enumerate(df.itertuples(index=False),start=2):
    d.append([r.incident_id,r.opened_at.to_pydatetime(),r.resolved_at.to_pydatetime(),r.priority,r.category,r.assignment_group,r.channel,r.reassignment_count,r.sla_target_hrs,
              None if pd.isna(r.csat) else r.csat, f'=ROUND((C{i}-B{i})*24,2)',f'=IF(K{i}<=I{i},"Met","Breached")',f'=TEXT(B{i},"yyyy-mm")'])
for c in d[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F4E79')
for c in 'BC':
    for cell in d[c][1:]: cell.number_format='yyyy-mm-dd hh:mm'
for c,w in zip('ABCDEFGHIJKLM',[13,17,17,14,16,20,9,12,11,7,13,10,12]): d.column_dimensions[c].width=w
d.freeze_panes='A2'; d.auto_filter.ref=f'A1:M{n+1}'
a=wb.create_sheet('SLA Dashboard',0); a['A1']='ITSM Incident & SLA Performance (formulas live on Data sheet)'; a['A1'].font=Font(bold=True,size=14,color='1F4E79')
def r_(c): return f'Data!${c}$2:${c}${n+1}'
kp=[('Total Incidents',f'=COUNTA({r_("A")})','#,##0'),('SLA Compliance %',f'=COUNTIF({r_("L")},"Met")/B3','0.0%'),('Avg Resolution (hrs)',f'=AVERAGE({r_("K")})','0.0'),
    ('Median Resolution (hrs)',f'=MEDIAN({r_("K")})','0.0'),('Avg Reassignments',f'=AVERAGE({r_("H")})','0.00'),('Avg CSAT (1-5)',f'=AVERAGE({r_("J")})','0.00'),('% Reassigned at least once',f'=COUNTIF({r_("H")},">0")/B3','0.0%')]
for i,(l,f,fm) in enumerate(kp,start=3): a.cell(i,1,l).font=Font(bold=True); a.cell(i,2,f).number_format=fm
H=PatternFill('solid',fgColor='1F4E79')
def block(r0,title,col,labels,chart='bar'):
    for j,h in enumerate([title,'Incidents','SLA Met','SLA %','Avg Hrs']):
        c=a.cell(r0,1+j,h); c.font=Font(bold=True,color='FFFFFF'); c.fill=H
    for i,l in enumerate(labels,start=r0+1):
        a.cell(i,1,l); a.cell(i,2,f'=COUNTIF({r_(col)},A{i})'); a.cell(i,3,f'=COUNTIFS({r_(col)},A{i},{r_("L")},"Met")')
        a.cell(i,4,f'=IFERROR(C{i}/B{i},0)').number_format='0.0%'; a.cell(i,5,f'=IFERROR(AVERAGEIFS({r_("K")},{r_(col)},A{i}),0)').number_format='0.0'
    a.conditional_formatting.add(f'D{r0+1}:D{r0+len(labels)}',ColorScaleRule(start_type='min',start_color='F8696B',end_type='max',end_color='63BE7B'))
    ch=LineChart() if chart=='line' else BarChart(); ch.title=f'SLA % by {title}'; ch.legend=None; ch.height=6.5; ch.width=14
    ch.add_data(Reference(a,min_col=4,min_row=r0,max_row=r0+len(labels)),titles_from_data=True); ch.set_categories(Reference(a,min_col=1,min_row=r0+1,max_row=r0+len(labels)))
    a.add_chart(ch,f'H{r0}'); return r0+len(labels)+3
r=12
r=block(r,'Priority','D',sorted(df.priority.unique()))
r=block(r,'Category','E',sorted(df.category.unique()))
r=block(r,'Assignment Group','F',sorted(df.assignment_group.unique()))
r=block(r,'Channel','G',sorted(df.channel.unique()))
r=block(r,'Month','M',sorted(df.opened_at.dt.strftime('%Y-%m').unique()),'line')
a.column_dimensions['A'].width=26
for c in 'BCDE': a.column_dimensions[c].width=13
wb.save('ITSM_SLA_Analysis.xlsx')
