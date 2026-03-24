# Decision Tree Example in Python
import streamlit as st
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

# Streamlit UI
st.title('Loan Approval Predictor (Decision Tree Demo)')
st.write('this is a simple demo using a **Decision Tree** model with dummy data')

# user inputs 
age = st.slider('select Age',20,60,30)
income = st.number_input('Enter Monthly Income',min_value=10000,max_value=100000,value=50000,step=100)
credit_Score = st.number_input('Enter credit score',min_value=300,max_value=900,value=700,step=10)

# predict button
if st.button('predict loan Approval'):
    new_data = pd.DataFrame({'Age':[age],'Income':[income],'CreditScore':[credit_Score]})
    prediction = clf.predict(new_data)[0]
    st.success(f'prediction:Loan Approved  {prediction}')

# show the decision tree diagram
st.subheader('Decision Tree Visualization')

fig,ax = plt.subplots(figsize=(10,6))
plot_tree(clf, feature_names=X.columns, class_names=clf.classes_, filled=True, rounded=True,ax=ax)
st.pyplot(fig)
# show tree rules
st.subheader('Decision Tree Rules (Text Form)')
rules = export_text(clf,feature_names=list(X.columns))
st.text(rules)
