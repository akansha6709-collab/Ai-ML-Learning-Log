# Ai-ML-Learning-Log
My Machine Learning journey — Linear Regression, Logistic Regression, Decision Tree, KNN, Naive Bayes, SVM, K-Means and more.
---

## Project 1: Pizza Price Prediction

**Algorithm:** Linear Regression
**Dataset:** Pizza sales dataset (diameter, topping, variant, size, extra sauce, extra cheese)
**Result:** R² Score = 0.46 (46% accuracy)

### What this project does:
- Reads pizza sales data
- Cleans price column (removes "Rp" and commas)
- Encodes text columns to numbers using LabelEncoder
- Trains a Linear Regression model
- Predicts pizza price based on features
- Checks correlation of each feature with price

### Libraries Used:
- pandas
- scikit-learn (LinearRegression, LabelEncoder, train_test_split, r2_score)

### Key Learning:
High correlation between feature and target = better prediction.
Diameter had the highest correlation with price.

---

*More projects coming soon: Logistic Regression, Naive Bayes, SVM, K-Means Clustering and more.*
