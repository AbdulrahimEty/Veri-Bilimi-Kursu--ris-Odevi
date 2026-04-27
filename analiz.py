import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pyexpat import model
from sklearn import metrics
from sklearn.neighbors import KNeighborsClassifier

# Atıl Samancıoğlu Udemy veri bilimi kursu bölüm 44 Iris ödevine ithafen yapılmıştır.

df = pd.read_csv('data/Iris.csv')

#print(df.head())

df = df.drop('Id', axis=1)

#print(df.info())
#print(df.describe())

X = df.drop('Species', axis=1)
y = df['Species']

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.25, random_state = 0)

from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

def calculate_matrix(y_true, y_pred, model_name):
    print(f"----------{model_name}----------")
    print("accuracy score: ", accuracy_score(y_true, y_pred))
    print("confusion matrix: ", confusion_matrix(y_true, y_pred))
    print("classification_report: ", classification_report(y_true, y_pred))
    print("------------------------------------")


models = {
    "Logistic Regression" : LogisticRegression(),
    "Support Vector Machine": SVC(),
    "Naives Bayes" : GaussianNB()
}

for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    calculate_matrix(y_test, y_pred, name)
