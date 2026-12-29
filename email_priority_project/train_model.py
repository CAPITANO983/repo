import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Load dataset
df = pd.read_csv("emails.csv")

df = df.dropna(subset=["email_text", "priority", "category"])

# Clean text and labels
df["email_text"] = df["email_text"].astype(str).str.strip()
df["priority"] = df["priority"].astype(str).str.strip().str.title()
df["category"] = df["category"].astype(str).str.strip().str.title()

df = df[df["email_text"] != ""]
df = df.drop_duplicates(subset=["email_text"])

X = df["email_text"]
y_priority = df["priority"]
y_category = df["category"]

print("Dataset size:", len(df))
print("\nCategory counts:")
print(y_category.value_counts())

# Split data, keeping category proportions similar
X_train, X_test, yp_train, yp_test, yc_train, yc_test = (
    train_test_split(
        X,
        y_priority,
        y_category,
        test_size=0.25,
        random_state=42,
        stratify=y_category
    )
)

# Priority model: retain regular Logistic Regression
priority_model = Pipeline([
    ("tfidf", TfidfVectorizer(
        ngram_range=(1, 2),
        sublinear_tf=True
    )),
    ("classifier", LogisticRegression(max_iter=2000))
])

priority_model.fit(X_train, yp_train)
priority_pred = priority_model.predict(X_test)

print("\n--- PRIORITY MODEL ---")
print("Accuracy:", round(
    accuracy_score(yp_test, priority_pred), 3
))


# Category model: balance the categories during training
category_model = Pipeline([
    ("tfidf", TfidfVectorizer(
        ngram_range=(1, 2),
        sublinear_tf=True
    )),
    ("classifier", LogisticRegression(
        max_iter=2000,
        class_weight="balanced"
    ))
])

category_model.fit(X_train, yc_train)
category_pred = category_model.predict(X_test)

print("\n--- BALANCED CATEGORY MODEL ---")
print("Accuracy:", round(
    accuracy_score(yc_test, category_pred), 3
))

categories = sorted(y_category.unique())

print("\nClassification Report:")
print(classification_report(
    yc_test,
    category_pred,
    labels=categories,
    zero_division=0
))

print("\nConfusion Matrix:")
matrix = confusion_matrix(
    yc_test,
    category_pred,
    labels=categories
)

print(pd.DataFrame(
    matrix,
    index=["Actual " + c for c in categories],
    columns=["Predicted " + c for c in categories]
))


# Retrain both models on all emails for the app
priority_model.fit(X, y_priority)
category_model.fit(X, y_category)

joblib.dump(priority_model, "priority_model.pkl")
joblib.dump(category_model, "category_model.pkl")

print("\nBoth updated models saved successfully!")