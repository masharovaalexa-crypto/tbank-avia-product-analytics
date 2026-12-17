import csv, collections, random
from pathlib import Path
steps=['Поиск','Выдача','Оффер','Чекаут','Покупка фронт','Покупка бэк','Успех']
sessions=collections.defaultdict(list)
with open('tbank_avia_raw.csv',encoding='utf-8-sig') as f:
    rows=csv.reader(f,delimiter=';')
    next(rows)
    for r in rows:
        sessions[r[4]].append((r[8],steps.index(r[7]),r[16]=='Успешные',r[3],r[1] or 'Unknown',r[0][:7],r[5],r[6],r[10]))
clients=collections.defaultdict(lambda:[0]*4)
counts=[[0]*7 for _ in range(3)]
groups=collections.defaultdict(lambda:[0]*10)
for events in sessions.values():
    _,_,_,client,p,month,src_name,channel,segment=events[0]
    won=any(e[2] for e in events)
    if p in ('android','ios'):
        j=2*int(p=='ios')
        clients[client][j]+=1
        clients[client][j+1]+=won
    seen={e[1] for e in events}
    if won: seen.add(6)
    depth=next((i for i in range(7) if i not in seen),7)
    depths=[depth]
    for strict in (True,False):
        k=0
        last=''
        for t,i,w,*rest in sorted(events):
            if strict and t==last: continue
            if k==5 and i==5 and w:
                k=7
                break
            if k<5 and i==k:
                k+=1
                last=t
        depths.append(6 if k==5 and any(e[1]==5 and (e[0]>last if strict else e[0]>=last) for e in events) else k)
    g=groups[month,p,src_name,channel,segment]
    g[0]+=1
    g[1]+=won
    for j in range(depth): g[j+2]+=1
    g[9]+=depths[1]==7
    for a,n in zip(counts,depths):
        for i in range(n): a[i]+=1
print(counts)
with open('results/path.csv','w',newline='',encoding='utf8') as f:
    out=csv.writer(f)
    out.writerow(['step','stage','presence','strict','allow_ties','step_pct','drop_pct','from_search_pct'])
    for i,n in enumerate(counts[0]):
        pct=100*n/counts[0][max(i-1,0)]
        out.writerow([i+1,steps[i],n,counts[1][i],counts[2][i],round(pct,2),round(100-pct,2),round(100*n/counts[0][0],2)])
sql=list(csv.DictReader(open('results/04_funnel.csv')))
assert all(a<=int(r['ordered_n'])<=b for a,b,r in zip(*counts[1:],sql))
cube=list(csv.DictReader(open('results/05_cube.csv',encoding='utf8')))
assert sum(int(r['sessions']) for r in cube)==len(sessions)==38561
assert sum(int(r['sessions'])*int(r['won']) for r in cube)==2364
# %%
# Выбираем клиентов целиком, сохраняя все их сессии на обеих платформах.
def difference(sample):
    a,b,c,d=map(sum,zip(*sample))
    return 100*(b/a-d/c)
pool=list(clients.values())
rng=random.Random(42)
boot=sorted(difference(rng.choices(pool,k=len(pool))) for _ in range(3000))
print(len(pool),round(difference(pool),3),round(boot[75],3),round(boot[2924],3))
