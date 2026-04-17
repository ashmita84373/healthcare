import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import joblib

df = pd.read_csv('patient_data.csv')

X = df.drop('Will_Revisit', axis=1)
y = df['Will_Revisit']

# Categorical columns to encode
cat_cols = ['Gender', 'Severity', 'Medication_Adherence', 'Followup_Advice', 'Health_Condition']
num_cols = ['Age', 'No_of_Visits', 'Days_Since_Last_Visit']

preprocessor = ColumnTransformer(
    transformers=[
        ('num', 'passthrough', num_cols),
        ('cat', OneHotEncoder(handle_unknown='ignore'), cat_cols)
    ])

model_pipeline = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
])

model_pipeline.fit(X, y)
joblib.dump(model_pipeline, 'revisit_model.pkl')
print("Healthcare Model Trained and Saved!")