"""Monte Carlo simulation used to balance the game economy.

Compares the original rules (OLD) with the rebalanced ones (NEW) for two assumed
player profiles: "tre" (a child still learning) and "thao" (a fluent player).
Answer times and accuracy are assumptions, not measured player data.

Run: python3 tools/balance_sim.py
"""
import random,math,statistics as S,itertools
random.seed(7)
P={'tre':dict(t=[3.0,4.8,3.6,6.0],a=[.93,.88,.90,.85]),'thao':dict(t=[1.3,2.3,1.6,3.2],a=[.98,.95,.96,.94])}
OLD=dict(xp=[0,10,35,80],lily=[0,0,0],zt=[1,1,1,1],floor=[5,2.6,1.5],rush=.25,
 cost=[[8,22,48],[10,25,55],[12,28,60],[14,32,68]],cr=[3,4,4,5],prop=False)
NEW=dict(xp=[0,60,240,600],lily=[2,1,0],zt=[1,1.25,1,1.6],floor=[5,2.6,1.5],rush=.06,
 cost=[[30,110,280],[40,130,320],[50,150,360],[60,180,420]],cr=[12,16,16,20],prop=True)
B=[1,2,2,3];W=[1,2,3,4];base=[8,4,2.2];MP=[1,2,3.5]
def run(c,p,z,tier,lvl):
  clock=75;steps=combo=0;sh=False;sc=0;ch=0;fz=False;ber=wood=cry=score=0;lily=c['lily'][tier]
  while True:
    L=min(5,steps//6)
    if c['prop']: tm=base[tier]*c['zt'][z]*(1-c['rush']*L)
    else: tm=max(c['floor'][tier],base[tier]-c['rush']*L)
    t=p['t'][z]*random.lognormvariate(-.06,.35)
    if tier: t=min(t, max(t*.75,.7))
    eff=tm+(5 if lvl>=3 and ch>=6 and t>tm else 0)
    if eff>tm: ch=0
    used=min(t,eff)
    if clock-used<=0:
      win=True;break
    clock-=used
    if t<=eff and random.random()<p['a'][z]:
      r=max(0,1-t/tm);pb=100*(z+1);rf=round(pb*.6*r) if r>=.6 else 0
      score+=round((pb+rf)*(MP[tier]+.25*L+(.5 if clock<=15 else 0))*(1+.05*min(combo,20)))
      steps+=1;combo+=1;ch+=1
      if lvl>=2 and not sh:
        sc+=1
        if sc==5: sh=True;sc=0
      ber+=[B[z],B[z]+1,max(B[z]+2,2*B[z])][tier]
      if combo>=3:
        w=[W[z],W[z]+2,2*W[z]+2][tier];wood+=w*(2 if lvl==4 else 1)
        if combo%3==0: cry+=[0,0,1,2][z]
      if tier==2 and combo%5==0: cry+=1
    elif sh: sh=False
    elif lily: lily-=1;combo=0;sc=0
    else: win=False;break
  if win and steps:
    ber+=2+B[z];wood+=(3+2*W[z])*(2 if lvl==4 else 1);cry+=1 if z>=2 or tier==2 else 0
  return dict(steps=steps,win=win,ber=ber,wood=wood,cry=cry,score=score)
def camp(c,p,tier=0):
  xp=wood=cry=0;items=sorted((c['cost'][i][j],c['cr'][i] if j==2 else 0,j) for i in range(4) for j in range(3))
  l4=None
  for n in range(1,2000):
    lvl=sum(xp>=x for x in c['xp']);r=run(c,p,lvl-1,tier,lvl)
    xp+=r['ber'];wood+=r['wood'];cry+=r['cry']
    if l4 is None and xp>=c['xp'][3]: l4=n
    while items and wood>=items[0][0] and cry>=items[0][1]: wood-=items[0][0];cry-=items[0][1];items.pop(0)
    if l4 and not items: return l4,n
for nm,c in(('OLD',OLD),('NEW',NEW)):
  print(nm,'wood',sum(map(sum,c['cost'])),'cry',sum(c['cr']))
  for pn,p in P.items():
    for tier in(0,1):
      x=[camp(c,p,tier) for _ in range(300)] if not(pn=='tre' and tier) else None
      if x: print(' camp',pn,'tier',tier+1,'L4 run',S.median(a for a,_ in x),'home',S.median(b for _,b in x))
    for z in range(4):
     for tier in range(3):
      R=[run(c,p,z,tier,z+1) for _ in range(3000)]
      print('  ',pn,'Z',z+1,'T',tier+1,'win%.2f'%S.mean(r['win'] for r in R),*(f"{k} {S.mean(r[k] for r in R):.1f}" for k in('steps','ber','wood','cry','score')))
for o in([-3,-2,-1,1,2,3,4],[-1,-2,-3,-4,-10,1,2,3,4,10]):
  q=list(itertools.combinations(o,2));print('middle',sum(a*b<0 for a,b in q)/len(q))
print('tmax L0..5',[[max(OLD['floor'][i],base[i]-.25*L) for L in range(6)] for i in range(3)])
