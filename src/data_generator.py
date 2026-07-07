import numpy as np
import pandas as pd
def generate_data(n=5000,seed=42):
 r=np.random.default_rng(seed); rec=r.exponential(30,n); freq=r.poisson(8,n)+1; mon=r.lognormal(5,.7,n); eng=r.random(n); disc=r.random(n); clv=freq*mon/(1+rec/30)*(0.8+0.4*eng)*(1-0.2*disc); return pd.DataFrame({"recency":rec,"frequency":freq,"monetary":mon,"engagement":eng,"discount":disc,"clv":clv})
