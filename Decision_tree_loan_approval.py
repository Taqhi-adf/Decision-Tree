# Decision Tree Example in Python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree
import matplotlib.pyplot as plt

# 1️⃣ Create dataset
data = {
    "Age": [25, 40, 35, 28, 50, 32, 45, 29, 38, 41],
    "Income": [30000, 60000, 45000, 25000, 80000, 35000, 70000, 28000, 55000, 65000],
    "CreditScore": [650, 720, 710, 600, 750, 690, 730, 610, 705, 740],
    "LoanApproved": ["No", "Yes", "Yes", "No", "Yes", "No", "Yes", "No", "Yes", "Yes"]
}

df = pd.DataFrame(data)

# Features and target
X = df[["Age", "Income", "CreditScore"]]
y = df["LoanApproved"]

# 2️⃣ Train Decision Tree
clf = DecisionTreeClassifier(criterion="entropy", max_depth=3, random_state= 42)
clf.fit(X, y)

# 3️⃣ Print tree rules (text format)
rules = export_text(clf, feature_names=list(X.columns))
print(rules)

# 4️⃣ Visualize the Decision Tree
plt.figure(figsize=(10,6))
plot_tree(clf, feature_names=X.columns, class_names=clf.classes_, filled=True, rounded=True)
plt.show()

# 5️⃣ Make Predictions on New Data
new_people = pd.DataFrame({
    "Age": [30, 42, 29],
    "Income": [50000, 65000, 25000],
    "CreditScore": [720, 690, 600]
})

predictions = clf.predict(new_people)

print("\n🔮 Predictions for new people:")
for i, pred in enumerate(predictions):
    print(f"Person {i+1}: {pred}")