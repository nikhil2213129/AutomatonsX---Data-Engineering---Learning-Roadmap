from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.ensemble import RandomForestRegressor
import pandas as pd

data = pd.DataFrame({
    'Size': [1400, 1600, None, 1700],
    'Bedrooms': [3, None, 2, 4],
    'Price': [250000, 280000, 200000, 310000]
})
print(data.head())

X = data[['Size','Bedrooms']]
Y = data['Price']

num_pipe = Pipeline([('impute', SimpleImputer(strategy='median')),
                     ('scale', StandardScaler())])
cat_pipe = Pipeline([('impute', SimpleImputer(strategy='most_frequent')),
                     ('encode', OneHotEncoder(handle_unknown='ignore'))])
pre = ColumnTransformer([('num', num_pipe,['Size'] ),
                         ('cat', cat_pipe, ['Bedrooms'])])
model = Pipeline([('pre', pre),
                  ('rf', RandomForestRegressor(n_estimators=200, random_state=42))])

model.fit(X, Y)
pre.fit(X)
transformed = pre.transform(X)
print(transformed)
print("predictions", model.predict(X))