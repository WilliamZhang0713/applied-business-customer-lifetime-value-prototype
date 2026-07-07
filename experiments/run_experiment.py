from src.data_generator import generate_data
from src.preprocessing import split
from src.baseline import RFMScore
from src.model import build_model
from src.evaluation import evaluate
import json, pathlib
df=generate_data(); Xtr,Xte,ytr,yte=split(df); b=RFMScore().fit(Xtr); m=build_model().fit(Xtr,ytr); pathlib.Path("outputs").mkdir(exist_ok=True); json.dump({"baseline":evaluate(yte,b.predict(Xte)),"model":evaluate(yte,m.predict(Xte))},open("outputs/metrics.json","w"),indent=2)
