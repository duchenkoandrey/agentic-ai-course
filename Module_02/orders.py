import csv,random,sqlite3,statistics
from pathlib import Path
from collections import defaultdict
from decimal import Decimal
from datetime import date,timedelta
from itertools import chain
import os
os.chdir(Path(__file__).parent)
r=random.Random(20261217)
types={'Стул':(1,5,15),'Кресло':(3,10,40),'Диван':(8,24,90),'Стол':(4,12,25),'Кровать':(6,16,55)}
with open('orders.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('id,date,item,hours,materials_eur,labor_eur,price_eur'.split(','))
 for i in range(1,10001):
  t=r.choice(list(types));a,b,m=types[t];h=r.randint(a,b);mat=r.randint(m,3*m);labor=20*h
  w.writerow([i,date(2025,1,1)+timedelta(days=r.randrange(365)),t,h,mat,labor,mat+labor+r.randint(0,20*h)])
with open('orders.csv',encoding='utf-8-sig') as f:
 rows=list(csv.DictReader(f))
assert len(rows)==10000 and {int(x['id']) for x in rows}==set(range(1,10001))
db=sqlite3.connect(':memory:')
db.execute('create table orders(id integer primary key,d text,item text,h int,m int,l int,p int)')
db.executemany('insert into orders values(?,?,?,?,?,?,?)',[tuple(x.values()) for x in rows])
out=db.execute('select item,count(*),sum(p),sum(m),sum(l),sum(p-m-l),avg(p-m-l) from orders group by item order by avg(p-m-l) desc').fetchall()
assert sum(x[1] for x in out)==10000
for t,n,p,m,l,v,avg in out:
 group=[x for x in rows if x['item']==t]
 assert n==len(group) and v==sum(int(x['price_eur'])-int(x['materials_eur'])-int(x['labor_eur']) for x in group)
with open('summary.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('item,count,revenue,materials,labor,balance,average'.split(','))
 for row in out:w.writerow([*row[:-1],round(row[-1],2)])
print(out, sum(x[5] for x in out))
