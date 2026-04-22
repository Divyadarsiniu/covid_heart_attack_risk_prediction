import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder,StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("dataset.csv")

df = df.drop("heart_attack_fatality_risk_probability",axis=1)

categorical = [
"sex",
"vaccine_type",
"smoking",
"diabetes",
"hypertension",
"prior_covid_infection",
"myocarditis_history"
]

le = LabelEncoder()

for col in categorical:
    df[col] = le.fit_transform(df[col])

X = df.drop("fatal_heart_attack_event",axis=1)
y = df["fatal_heart_attack_event"]

X_train,X_test,y_train,y_test = train_test_split(
X,y,test_size=0.2,random_state=42
)

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = RandomForestClassifier(
n_estimators=300,
max_depth=12,
random_state=42
)

model.fit(X_train,y_train)

pred = model.predict(X_test)

print("Accuracy:",accuracy_score(y_test,pred))

pickle.dump(model,open("model.pkl","wb"))
pickle.dump(scaler,open("scaler.pkl","wb"))