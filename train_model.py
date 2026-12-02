import joblib, pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import r2_score

df = pd.read_csv("House rent.csv")
for c in ["Area", "Bedrooms", "Age", "Rent"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")
df = df.dropna().drop_duplicates()
df = df[(df["Area"] > 0) & (df["Bedrooms"] > 0) & (df["Age"] >= 0) & (df["Rent"] > 0)]
df = df[df["Rent"] <= df["Rent"].quantile(0.99)]

X = df[["Area", "Bedrooms", "Age"]]
y = df["Rent"]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)
for name, m in [("Ridge", Ridge()), ("RF", RandomForestRegressor(random_state=42)), ("GB", GradientBoostingRegressor(random_state=42))]:
    m.fit(X_tr, y_tr)
    print(name, "R2:", round(r2_score(y_te, m.predict(X_te)), 4))

grid = GridSearchCV(RandomForestRegressor(random_state=42), {"n_estimators": [100, 200], "max_depth": [None, 10]}, cv=3, scoring="r2")
grid.fit(X_tr, y_tr)
r2 = r2_score(y_te, grid.best_estimator_.predict(X_te))
print("Tuned RF R2:", round(r2, 4), "| Best:", grid.best_params_)
joblib.dump(grid.best_estimator_, "model.joblib")
print("Saved model.joblib")
