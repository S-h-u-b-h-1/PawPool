"""Paired held-out evaluation of fee-sensitive policy selection. Synthetic records only."""
from fit import model,hold,offers
from random import Random
from statistics import mean,stdev
import json,math
def net_gift(amount,rate,fixed):
    return max(0,amount*100-min(amount*100,math.ceil(amount*100*round(rate*10000)/10000)+round(fixed*100)))/100
def choose(d,c,cap,goal,rate,fixed,adaptive=True):
    feasible=[a for a in offers if a<=min(cap,goal) and net_gift(a,rate,fixed)>0]
    if not feasible:return 0
    if not adaptive:return max([a for a in feasible if a<=5],default=0)
    return max(feasible,key=lambda a:(net_gift(a,rate,fixed)*model[f'{d}-{c}'][str(a)]['mean'],-a))
def evaluate(rate,fixed,hosting):
    rng=Random(107);a,b=[],[];changes=0
    for days,cause,ask,accepted in hold:
        cap=rng.choice([0,2,5,10,10,10]); goal=rng.choice([1,3,8,30,100])
        x=choose(days,cause,cap,goal,rate,fixed)
        y=choose(days,cause,cap,goal,rate,fixed,False)
        changes+=x!=y
        observed=3*accepted*net_gift(ask,rate,fixed)
        a.append(observed if ask==x else 0);b.append(observed if ask==y else 0)
    diff=[i-j for i,j in zip(a,b)]
    delta=mean(diff)*1000;radius=1.96*stdev(diff)/len(diff)**.5*1000
    return {'variable_fee_pct':100*rate,'fixed_fee_rm':fixed,'hosting_per_1000_rm':hosting,
            'adaptive_net_rm':round(mean(a)*1000-hosting,2),'flat_net_rm':round(mean(b)*1000-hosting,2),
            'delta_rm':round(delta,2),'ci_low':round(delta-radius,2),'ci_high':round(delta+radius,2),'changed':changes,'n':len(a)}
for rate in (0,.025,.05):
    for fixed in (0,.5,2):
        for cap in range(11):
            for goal in range(11):
                for d in (1,3,7):
                    for c in ('food','transport'):
                        for a in (True,False):
                            offer=choose(d,c,cap,goal,rate,fixed,a)
                            assert offer==0 or (offer<=min(cap,goal) and net_gift(offer,rate,fixed)>0)
scenarios=[evaluate(*x) for x in [(0,0,0),(.025,.5,2),(.05,1,10),(.05,2,10)]]
print('Synthetic fee sensitivity, per 1,000 visitors, MYR')
for x in scenarios:print(x)
with open('cost.json','w') as f:json.dump(scenarios,f,indent=2)
