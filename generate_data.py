"""Regenerates the three synthetic practice datasets (fixed random seeds, so results are reproducible)."""
import numpy as np, pandas as pd
import os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
# ---------- 1 HR attrition ----------
r=np.random.default_rng(11); n=1500
dept=r.choice(['Sales','Research & Development','Human Resources','IT','Finance'],n,p=[.28,.34,.08,.18,.12])
roles={'Sales':['Sales Executive','Sales Representative','Sales Manager'],'Research & Development':['Research Scientist','Lab Technician','Research Director'],
'Human Resources':['HR Executive','HR Manager'],'IT':['Software Engineer','Support Analyst','IT Manager'],'Finance':['Accountant','Financial Analyst','Finance Manager']}
role=[r.choice(roles[d]) for d in dept]
age=np.clip(r.normal(37,9,n).round(),19,60).astype(int)
gender=r.choice(['Male','Female'],n,p=[.55,.45])
yrs=np.clip((age-19)*r.uniform(0,.5,n),0,35).round().astype(int)
inc=np.clip(2500+yrs*320+r.normal(0,1500,n)+np.where(np.isin(role,['Sales Manager','Research Director','IT Manager','HR Manager','Finance Manager']),5000,0),1800,20000).round(-1).astype(int)
ot=r.choice(['Yes','No'],n,p=[.28,.72]); js=r.choice([1,2,3,4],n,p=[.2,.2,.3,.3]); dist=r.integers(1,30,n)
wlb=r.choice([1,2,3,4],n,p=[.1,.2,.5,.2])
z=-2.0+1.1*(ot=='Yes')+0.45*(js<=2)-0.00012*(inc-6000)-0.03*yrs+0.015*dist+0.3*(wlb==1)+0.4*(age<28)
pr=1/(1+np.exp(-z)); att=np.where(r.random(n)<pr,'Yes','No')
pd.DataFrame(dict(EmployeeID=np.arange(1001,1001+n),Age=age,Gender=gender,Department=dept,JobRole=role,MonthlyIncome=inc,YearsAtCompany=yrs,OverTime=ot,JobSatisfaction=js,WorkLifeBalance=wlb,DistanceFromHome=dist,Attrition=att)).to_csv(B+'02-employee-attrition-excel/data/hr_attrition.csv',index=False)
# ---------- 2 ecommerce ----------
r=np.random.default_rng(22); nc=2000
cust=pd.DataFrame(dict(customer_id=np.arange(1,nc+1),signup_date=pd.to_datetime('2024-01-01')+pd.to_timedelta(r.integers(0,700,nc),unit='D'),
 city=r.choice(['Mumbai','Delhi','Bengaluru','Hyderabad','Chennai','Pune','Kolkata','Visakhapatnam'],nc),channel=r.choice(['Organic','Paid Ads','Referral','Social'],nc,p=[.35,.3,.15,.2])))
cats={'Electronics':(1500,25000),'Fashion':(300,4000),'Home & Kitchen':(250,6000),'Beauty':(150,2500),'Books':(100,900),'Sports':(400,7000)}
prod=[]
for i,(c,(lo,hi)) in enumerate(cats.items()):
    for j in range(10): prod.append((i*10+j+1,f'{c} Item {j+1}',c,int(r.integers(lo,hi))))
prod=pd.DataFrame(prod,columns=['product_id','product_name','category','price'])
rows=[];items=[];oid=1
for _,c in cust.iterrows():
    k=1+r.poisson(2.2*(1.3 if c.channel=='Referral' else 1)); d=c.signup_date+pd.Timedelta(days=int(r.integers(0,15)))
    for _ in range(k):
        if d>pd.Timestamp('2025-12-31'): break
        st=r.choice(['Delivered','Delivered','Delivered','Delivered','Cancelled','Returned'],p=[.8,.0,.0,.0,.1,.1]) if False else r.choice(['Delivered','Cancelled','Returned'],p=[.84,.08,.08])
        rows.append((oid,c.customer_id,d.date(),st))
        for _ in range(int(r.integers(1,4))):
            p=prod.iloc[int(r.integers(0,len(prod)))]; items.append((oid,p.product_id,int(r.integers(1,3)),p.price))
        oid+=1; d+=pd.Timedelta(days=int(r.exponential(50))+3)
orders=pd.DataFrame(rows,columns=['order_id','customer_id','order_date','status']); items=pd.DataFrame(items,columns=['order_id','product_id','quantity','unit_price'])
base=B+'03-ecommerce-rfm-cohort-sql/data/'
cust.to_csv(base+'customers.csv',index=False);prod.to_csv(base+'products.csv',index=False);orders.to_csv(base+'orders.csv',index=False);items.to_csv(base+'order_items.csv',index=False)
# ---------- 4 ITSM ----------
r=np.random.default_rng(44); n=10000
opened=pd.to_datetime('2025-01-01')+pd.to_timedelta(r.integers(0,365*24*60,n),unit='m')
pri=r.choice(['P1 - Critical','P2 - High','P3 - Moderate','P4 - Low'],n,p=[.04,.16,.5,.3])
sla={'P1 - Critical':4,'P2 - High':8,'P3 - Moderate':24,'P4 - Low':72}
cat=r.choice(['Access Request','Software','Hardware','Network','Email','Password Reset','Database'],n,p=[.28,.16,.12,.1,.1,.18,.06])
grp=np.where(np.isin(cat,['Access Request','Password Reset']),'IAM Support',np.where(np.isin(cat,['Hardware','Network']),'Infrastructure',np.where(cat=='Database','DBA Team','Application Support')))
chan=r.choice(['Portal','Email','Phone','Chat'],n,p=[.4,.25,.2,.15])
reas=r.poisson(.6,n); base=np.array([sla[p] for p in pri])
hrs=np.clip(base*r.lognormal(-.35,.65,n)*(1+.25*reas)*np.where(cat=='Password Reset',.2,1)*np.where(np.isin(chan,['Chat']),.8,1),.2,400)
res=opened+pd.to_timedelta((hrs*60).round(),unit='m')
df=pd.DataFrame(dict(incident_id=[f'INC{1000000+i}' for i in range(n)],opened_at=opened,resolved_at=res,priority=pri,category=cat,assignment_group=grp,channel=chan,reassignment_count=reas,sla_target_hrs=base,
  csat=np.where(r.random(n)<.45,r.choice([1,2,3,4,5],n,p=[.05,.08,.17,.35,.35]),np.nan))).sort_values('opened_at')
df.to_csv(B+'01-itsm-sla-incident-analytics/data/itsm_incidents.csv',index=False)

print('datasets generated')
