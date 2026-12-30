const {createLedger}=require('./ledger'),assert=require('node:assert/strict');
const l=createLedger();const request={id:'synthetic-1',cause:'food',cents:500,cap:500,consent:true};
const r=l.pledge(request);assert.equal(r.netCents,437);assert.equal(l.balance('food'),18437);assert.equal(l.balance('transport'),8500);
assert.equal(l.pledge(request).replayed,true);assert.equal(l.balance('food'),18437);
for(const v of [{consent:false},{cap:499},{cents:-1},{cause:'unapproved'},{cents:8000,cap:8000},{rateBps:10001},{fixedCents:500}]){
 assert.throws(()=>l.pledge({...request,id:'invalid',...v}));
}
assert.throws(()=>l.pledge({...request,cents:200}));
const x=createLedger({food:1000},{food:900});
assert.throws(()=>x.pledge({...request,cents:101,cap:101,fixedCents:0}));
assert.equal(x.pledge({...request,cents:100,cap:100,rateBps:0,fixedCents:0}).balanceCents,1000);
console.log('PASS: receipt, exact fee, replay, opt-in, cap, goal, malformed input, cause isolation and zero-net rejection.');
