from pathlib import Path
import json,subprocess,sys
output=subprocess.run([sys.executable,'fit.py'],check=True,capture_output=True,text=True).stdout
print(output)
Path('PawPool.html').write_text(Path('site.in').read_text().replace('__MODEL__',Path('policy.json').read_text()))
cells=[dict(cell_type='markdown',metadata={},source=['# PawPool | Synthetic feasibility study\nRandomized offers train a smoothed Bernoulli model by check-in count and cause. Evaluate expected gift value using inverse propensity weighting on 3,000 independent synthetic visits. The baseline always asks RM 5. The paired experiment draws voluntary limits of 0, 2, 5 or 10 with probabilities 1/6, 1/6, 1/6 and 1/2. It compares the model with a capped RM 5 policy. The approximate 95% interval uses paired per-visit differences, conditional on the trained policy. Neither experiment measures actual donations. No live data, payment processing or scraping.\n']),dict(cell_type='code',metadata={},execution_count=1,outputs=[dict(output_type='stream',name='stdout',text=output.splitlines(True))],source=Path('fit.py').read_text().splitlines(True))]
Path('PawPool.ipynb').write_text(json.dumps(dict(nbformat=4,nbformat_minor=4,cells=cells,metadata={'kernelspec':dict(name='python3',display_name='Python 3',language='python')})))
