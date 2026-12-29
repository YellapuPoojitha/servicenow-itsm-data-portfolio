import sqlite3,pandas as pd,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('sql_results',exist_ok=True)
con=sqlite3.connect(':memory:'); pd.read_csv('data/itsm_incidents.csv').to_sql('incidents',con,index=False)
out=[]
for b in re.split(r'\n(?=-- Q\d)',open('itsm_queries.sql').read()):
    m=re.search(r'-- Q\d+ name: (\w+)',b)
    if not m: continue
    df=pd.read_sql('\n'.join(l for l in b.split('\n') if not l.startswith('--')),con); df.to_csv(f'sql_results/{m.group(1)}.csv',index=False)
    out.append(f'### {m.group(1)}\n\n'+df.to_markdown(index=False)+'\n')
open('sql_results/summary.md','w').write('\n'.join(out)); print('\n'.join(out))
