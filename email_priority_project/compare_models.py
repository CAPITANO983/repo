import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

# Load dataset
df = pd.read_csv("emails.csv")
df = df.dropna(subset=["email_text", "priority", "category"])
df = df.drop_duplicates(subset=["email_text"])

X = df["email_text"]
categories = sorted(df["category"].unique())

# Split data
X_train, X_test, yp_train, yp_test, yc_train, yc_test = (
    train_test_split(
        X,
        df["priority"],
        df["category"],
        test_size=0.25,
        random_state=42,
        stratify=df["priority"]
    )
)

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Naive Bayes": MultinomialNB()
}

for name, classifier in models.items():

    # Train category model
    category_model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
        ("classifier", classifier)
    ])

    category_model.fit(X_train, yc_train)
    category_pred = category_model.predict(X_test)

    print("\n==============================")
    print("MODEL:", name)
    print("==============================")

    print(
        "Category accuracy:",
        round(accuracy_score(yc_test, category_pred), 3)
    )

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