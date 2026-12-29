import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

df = pd.read_csv("data/customer_data_cleaned.csv")
features = ["Age","Annual_Income_INR","Days_Since_Last_Purchase",
            "Purchases_Last_12M","Avg_Order_Value_INR",
            "Web_Visits_Last_30D","Store_Visits_Last_30D"]
X = StandardScaler().fit_transform(df[features])
model = KMeans(n_clusters=4, random_state=42, n_init=20)
df["Cluster"] = model.fit_predict(X)
print("Silhouette score:", round(silhouette_score(X, df["Cluster"]), 3))
# Cluster labels should be interpreted from cluster profile means.
profile = df.groupby("Cluster")[features].mean().round(1)
print(profile)
df.to_csv("outputs/customer_segments.csv", index=False)
