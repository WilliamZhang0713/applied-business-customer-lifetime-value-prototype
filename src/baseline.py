class RFMScore:
 def fit(self,X,y=None): return self
 def predict(self,X): return X.frequency*X.monetary/(1+X.recency)
