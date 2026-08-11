#----------------------------------- Pizza_Price_Prediction----------------------------------------------------

import pandas as pd

df = pd.read_csv(r"C:\Users\Akansha Singh\Downloads\pizza_v1 (1).csv")
print(df.head())
print(df.info())

df['price_rupiah'] = df['price_rupiah'].str.replace('Rp','').str.replace(',','').astype(int)
# print(df['price_rupiah'])

from sklearn.preprocessing import LabelEncoder
encoder = LabelEncoder()

for col in df.select_dtypes(include=object).columns:
    df[col] = encoder.fit_transform(df[col])

x = df[['diameter','topping','variant','size','extra_sauce','extra_cheese']]
y = df['price_rupiah']

from sklearn.model_selection import train_test_split
x_train, x_test, y_train, y_test = train_test_split(x,y, test_size=0.25, random_state=0)

from sklearn import linear_model
regr = linear_model.LinearRegression()
regr.fit(x_train,y_train)

predicted = regr.predict(x_test)

from sklearn.metrics import r2_score
print(r2_score(y_test, predicted))
print(df.corr()['price_rupiah'].sort_values(ascending=False))


