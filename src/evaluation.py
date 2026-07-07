from sklearn.metrics import mean_absolute_error,mean_squared_error
import numpy as np
def evaluate(y,p): return {"rmse":float(np.sqrt(mean_squared_error(y,p))),"mae":float(mean_absolute_error(y,p))}
