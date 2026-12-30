// Distinct local simulator. No currency transfer, no account, no donor identity.
function createLedger(goals={food:25000,transport:25000},opening={food:18000,transport:8500}){
 const balances={...opening},receipts=new Map();
 return {
  remaining:cause=>goals[cause]-balances[cause],
  balance:cause=>balances[cause],
  pledge({id,cause,cents,cap,rateBps=250,fixedCents=50,consent}){
   if(typeof id!=='string'||!id||id.length>80||!Object.hasOwn(goals,cause)||consent!==true||
      !Number.isSafeInteger(cents)||!Number.isSafeInteger(cap)||cents<=0||cap<cents||
      !Number.isInteger(rateBps)||rateBps<0||rateBps>10000||!Number.isInteger(fixedCents)||fixedCents<0) throw Error('Check consent, amount, cap and purpose.');
   const prior=receipts.get(id);
   if(prior){
    if(prior.cause!==cause||prior.grossCents!==cents||prior.cap!==cap||prior.rateBps!==rateBps||prior.fixedCents!==fixedCents)throw Error('Conflicting repeated pledge.');
    return {...prior,replayed:true};
   }
   const fee=Math.min(cents,Math.ceil(cents*rateBps/10000)+fixedCents),net=cents-fee;
   if(cents>this.remaining(cause)||net<=0)throw Error('No remaining room or positive net gift.');
   balances[cause]+=net;
   const receipt={id,cause,cap,rateBps,fixedCents,grossCents:cents,feeCents:fee,netCents:net,balanceCents:balances[cause],mode:'SIMULATION'};
   receipts.set(id,receipt);return {...receipt,replayed:false}
  }
 }
}
if(typeof module!=='undefined')module.exports={createLedger};
