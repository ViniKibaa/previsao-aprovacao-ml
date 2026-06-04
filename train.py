import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

df = pd.read_csv("alunos.csv")

X = df[["nota1", "nota2", "frequencia"]]
y = df["resultado"]

modelo = RandomForestClassifier()

modelo.fit(X, y)

with open("modelo.pkl", "wb") as f:
    pickle.dump(modelo, f)

print("Modelo treinado com sucesso!")