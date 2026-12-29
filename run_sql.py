"""Loads the CSVs into SQLite, runs every query in queries.sql, saves results/*.csv and results/summary.md"""
import sqlite3, pandas as pd, re, os
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here); os.makedirs('results',exist_ok=True)
if os.path.exists('ecommerce.db'): os.remove('ecommerce.db')
con=sqlite3.connect('ecommerce.db'); con.executescript(open('schema.sql').read())
for t in ['customers','products','orders','order_items']:
    pd.read_csv(f'data/{t}.csv').to_sql(t,con,if_exists='append',index=False)
txt=open('queries.sql').read(); out=[]
for block in re.split(r'\n(?=-- Q\d)',txt):
    title=block.split('\n')[0]; name=re.search(r'-- name: (\w+)',block).group(1)
    sql='\n'.join(l for l in block.split('\n') if not l.startswith('--'))
    df=pd.read_sql(sql,con); df.to_csv(f'results/{name}.csv',index=False)
    out.append(f'### {title[3:]}\n\n'+df.head(12).to_markdown(index=False)+'\n')
open('results/summary.md','w').write('\n'.join(out)); print(open('results/summary.md').read())
