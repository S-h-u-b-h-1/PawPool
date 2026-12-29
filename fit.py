"""Synthetic randomized offers. This is a feasibility simulation, never observed donor behavior."""
import random, json
rng=random.Random(1229)
offers=[2,5,10]
rows=[]
for i in range(9000):
    days=rng.choice([1,3,7])
    cause=rng.choice(['food','transport'])
    amount=rng.choice(offers)
    p={1:[.13,.045,.011],3:[.16,.105,.035],7:[.18,.145,.095]}[days][offers.index(amount)]
    if cause=='transport':p*=.85
    rows.append((days,cause,amount,int(rng.random()<p)))
train,hold=rows[:6000],rows[6000:]
def score(days,cause,amount):
    s=[p for d,c,a,p in train if (d,c,a)==(days,cause,amount)]
    return {'n':len(s),'hits':sum(s),'mean':(1+sum(s))/(2+len(s))}
model={f'{d}-{c}':{str(a):score(d,c,a) for a in offers} for d in [1,3,7] for c in ['food','transport']}
def policy(d,c):
    return max(offers,key=lambda a:model[f'{d}-{c}'][str(a)]['mean']*a)
def evaluate(rule):
    weighted=[3*p*a if a==rule(d,c) else 0 for d,c,a,p in hold]
    avg=sum(weighted)/len(hold)
    se=(sum((x-avg)**2 for x in weighted)/((len(hold)-1)*len(hold)))**.5
    return {'MYR per 1000':round(1000*avg,1),'approximate standard error':round(1000*se,1)}
results={'adaptive':evaluate(policy),'flat 5':evaluate(lambda d,c:5)}
print('Synthetic holdout only',results)
print({k:policy(int(k[0]),k[2:]) for k in model})
assert len(model)==6 and all(o['n']>200 for x in model.values() for o in x.values())
with open('policy.json','w') as file:json.dump({'model':model,'results':results},file)

# Assign the same independent opt-out and cap to both policies on each held-out visit.
# Capped baseline uses the largest allowed offer up to RM 5. The random logger
# assigned three amounts uniformly, so matching outcomes have weight three.
import statistics
caps=random.Random(107)
def choose(d,c,cap,adaptive):
    feasible=[a for a in offers if a<=cap]
    if not feasible:return 0
    if adaptive:return max(feasible,key=lambda a:model[f'{d}-{c}'][str(a)]['mean']*a)
    return max(a for a in feasible if a<=5)
for cap in range(11):
    for d in [1,3,7]:
        for c in ('food','transport'):
            for rule in [True,False]:
                ask=choose(d,c,cap,rule)
                assert 0<=ask<=cap and (ask or cap<2)
def paired(rows):
    diff=[];totals=[0,0];skipped=0;changed=0
    for d,c,a,y in rows:
        cap=caps.choice([0,2,5,10,10,10])
        selected=[choose(d,c,cap,b) for b in [True,False]]
        skipped+=not selected[0];changed+=selected[0]!=selected[1]
        income=[3*y*a if ask==a else 0 for ask in selected]
        for i in range(2):totals[i]+=income[i]
        diff.append(income[0]-income[1])
    n=len(diff);mean=statistics.mean(diff)*1000
    margin=1.96*statistics.stdev(diff)*1000/(n**.5)
    return dict(n=n,skip=skipped,changed=changed,adaptive=round(1000*totals[0]/n,1),
                fixed=round(1000*totals[1]/n,1),delta=round(mean,1),lo=round(mean-margin,1),hi=round(mean+margin,1))
comparison=paired(hold)
print('Paired simulation per 1000 visits, approximate 95% interval',comparison)
with open('policy.json','w') as file:json.dump({'model':model,'results':results,'capped':comparison},file)
