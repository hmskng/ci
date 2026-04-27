import pandas as pd
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix

# --- 1. Data Preparation ---
data_bundle = load_wine()
features = pd.DataFrame(data_bundle.data, columns=data_bundle.feature_names)
target = pd.Series(data_bundle.target)

print("--- Dataset Preview (Wine) ---")
print(features.head(), "\n")

# --- 2. Configuration & Splitting ---
VAL_SIZE = 0.2
SEED = 42

train_X, test_X, train_y, test_y = train_test_split(
    features, target, test_size=VAL_SIZE, stratify=target, random_state=SEED
)

# --- 3. Model Initialization ---
classifier = RandomForestClassifier(n_estimators=100, criterion='gini', random_state=SEED)
classifier.fit(train_X, train_y)

# --- 4. Performance Validation (K-Fold) ---
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
metrics = ['accuracy', 'precision_macro', 'recall_macro', 'f1_macro']

cv_results = cross_validate(classifier, train_X, train_y, cv=skf, scoring=metrics)

print("--- Cross-Validation Metrics (Mean) ---")
for metric_name in metrics:
    avg_score = cv_results[f'test_{metric_name}'].mean()
    print(f"{metric_name.replace('_macro', '').capitalize():<10} : {avg_score:.4f}")

# --- 5. Final Hold-out Evaluation ---
predictions = classifier.predict(test_X)

print("\n--- Final Test Set Results ---")
print(classification_report(test_y, predictions, target_names=data_bundle.target_names))

print("--- Confusion Matrix ---")
print(confusion_matrix(test_y, predictions))

