# PawPool • budget deployment concept

Open PawPool.html and switch between causes and check-in counts. Test RM 0 to verify a no-ask state. A pledge is a browser simulation, never a transaction. Reload to reset. The fixture and acceptance rates are invented to test the mechanism. No actual uplift, donation or adoption claim is supported.

Run python3 build.py to reproduce the artifact and notebook. The site ranks offers using a beta-binomial posterior mean with a uniform prior. The simple policy picks the highest estimated value under a hard visitor cap. A valid pilot must monitor donor fatigue, allow opt-out and compare a fixed ask against the adaptive policy on held-out visits. Treat capped visitors as a separate population.

Next steps include testing a consent-based digital fundraising handoff using a sandbox, verifying deployment costs, publishing a working demo and Kaggle notebook and filming an end-to-end demonstration under three minutes. Never call the live PetFinder site.

### Paired cost test

On 3,000 synthetic, randomly assigned visits the estimated gap between the capped policy and a capped RM 5 baseline is RM 34 per thousand visits. Its approximate 95% interval spans −52.5 to +120.5. Keep the simple policy as the control. The same records support both estimates. A corresponding live pilot would need consent, a predeclared outcome such as net gifts per eligible visitor after fees and a stopping rule for donor complaints. The tool never calls a payment service.

### 30 December: consent and net gift rehearsal

The local checkout now asks the visitor to opt in. A session has a synthetic receipt identifier, the gross amount, rounded illustrative processing fee and a net shelter balance; repeating the same receipt cannot count a second gift. Conflicting repeats, over-cap requests, zero-net payments and unapproved causes are rejected. It is a browser-only mock, without an external payment provider or actual fundraising.

The notebook now includes four explicit fee and hosting assumptions and a paired held-out comparison under a randomized remaining-goal constraint. The fee-sensitive policy only chooses offers allowed by the cap and remaining goal. Run `python build.py && node ledger_test.js`. The fee parameters are examples, not a provider quote; all intervals include zero. A consenting real partner and an approved sandbox remain necessary before any live payment test.
