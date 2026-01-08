import pandas as pd
import pickle
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score


# Load dataset
df = pd.read_csv("kidney_disease.csv")


# Fix target label explicitly
df['classification'] = (
    df['classification']
    .astype(str)
    .str.strip()
    .str.lower()
)

df['classification'] = df['classification'].map({
'ckd': 1,
'notckd': 0
})


# Separate features and target
X = df.drop(columns=['classification','id'], axis = 1)
y = df['classification']


# Identify column types
num_cols = X.select_dtypes(include=['int64', 'float64']).columns
cat_cols = X.select_dtypes(include=['object']).columns


# Preprocessing pipelines
numeric_transformer = Pipeline([
('imputer', SimpleImputer(strategy='median')),
('scaler', StandardScaler())
])


categorical_transformer = Pipeline([
('imputer', SimpleImputer(strategy='most_frequent')),
('encoder', OneHotEncoder(handle_unknown='ignore'))
])


preprocessor = ColumnTransformer([
('num', numeric_transformer, num_cols),
('cat', categorical_transformer, cat_cols)
])


# Full ML pipeline
pipeline = Pipeline([
('preprocessing', preprocessor),
('model', RandomForestClassifier(
n_estimators=200,
max_depth=10,
random_state=42
))
])


# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
X, y, test_size=0.2, random_state=42, stratify=y
)


# Train model
pipeline.fit(X_train, y_train)


# Evaluate
y_pred = pipeline.predict(X_test)
y_proba = pipeline.predict_proba(X_test)[:, 1]


print("Accuracy:", accuracy_score(y_test, y_pred))
print("ROC-AUC:", roc_auc_score(y_test, y_proba))
print(classification_report(y_test, y_pred))


# Cross-validation
cv_scores = cross_val_score(
pipeline,
X,
y,
cv=5,
scoring='roc_auc'
)


print("CV ROC-AUC scores:", cv_scores)
print("Mean CV ROC-AUC:", cv_scores.mean())


# Save pipeline
with open("ckd_pipeline.pkl", "wb") as f:
    pickle.dump(pipeline, f)