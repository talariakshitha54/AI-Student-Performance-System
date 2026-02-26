import numpy as np
import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

# ----------------------------
# STEP 1: Create Dataset
# ----------------------------

np.random.seed(42)

data_size = 200

data = {
    "study_hours": np.random.randint(0, 12, data_size),
    "attendance": np.random.randint(40, 100, data_size),
    "previous_marks": np.random.randint(30, 100, data_size),
    "assignments": np.random.randint(0, 10, data_size),
}

df = pd.DataFrame(data)

df["result"] = (
    (df["study_hours"] > 4) &
    (df["attendance"] > 60) &
    (df["previous_marks"] > 50)
).astype(int)

# ----------------------------
# STEP 2: Split Data
# ----------------------------

X = df[["study_hours", "attendance", "previous_marks", "assignments"]]
y = df["result"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ----------------------------
# STEP 3: Train Multiple Models
# ----------------------------

models = {
    "Logistic Regression": LogisticRegression(),
    "Random Forest": RandomForestClassifier(),
    "SVM": SVC(probability=True)
}

best_model = None
best_accuracy = 0
best_y_pred = None
accuracies = {}

for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    accuracies[name] = acc
    print(f"{name} Accuracy: {acc}")

    if acc > best_accuracy:
        best_accuracy = acc
        best_model = model
        best_y_pred = y_pred

# ----------------------------
# STEP 4: Confusion Matrix
# ----------------------------

cm = confusion_matrix(y_test, best_y_pred)
print("Confusion Matrix:")
print(cm)

# Save confusion matrix
pickle.dump(cm, open("confusion_matrix.pkl", "wb"))

# Save model comparison scores
pickle.dump(accuracies, open("model_scores.pkl", "wb"))

# ----------------------------
# STEP 5: Save Best Model
# ----------------------------

pickle.dump(best_model, open("student_model.pkl", "wb"))

print("Best Model Saved Successfully!")