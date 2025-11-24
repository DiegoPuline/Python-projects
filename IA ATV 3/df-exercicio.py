from sklearn.datasets import fetch_openml

data = fetch_openml("adult", version=2, as_frame=True)

df = data.frame
print(df[["age", "class"]])

df = df.dropna()