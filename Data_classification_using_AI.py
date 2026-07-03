# ---------------------------------------------
# Project 2 : Data Classification Using AI
# Name : ___________________
# ---------------------------------------------

# Import required libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# -----------------------------
# Step 1 : Load the Dataset
# -----------------------------
print("Loading Dataset...\n")

iris = load_iris()

X = iris.data
y = iris.target

print("Dataset Loaded Successfully!")
print("Total Number of Samples :", len(X))
print("Number of Features :", len(X[0]))
print("Flower Names :", iris.target_names)

# -----------------------------
# Step 2 : Split Dataset
# -----------------------------
print("\nSplitting Dataset...")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=10
)

print("Training Data :", len(X_train))
print("Testing Data :", len(X_test))

# -----------------------------
# Step 3 : Create AI Model
# -----------------------------
print("\nCreating Decision Tree Model...")

model = DecisionTreeClassifier()

# -----------------------------
# Step 4 : Train the Model
# -----------------------------
print("Training Model...")

model.fit(X_train, y_train)

print("Training Completed Successfully!")

# -----------------------------
# Step 5 : Predict Test Data
# -----------------------------
prediction = model.predict(X_test)

# -----------------------------
# Step 6 : Check Accuracy
# -----------------------------
accuracy = accuracy_score(y_test, prediction)

print("\nModel Accuracy = ", round(accuracy * 100, 2), "%")

# -----------------------------
# Step 7 : Predict New Data
# -----------------------------
print("\nPredicting New Flower...")

new_flower = [[5.1, 3.5, 1.4, 0.2]]

result = model.predict(new_flower)

print("Prediction Result :", iris.target_names[result[0]])

print("\nProject Completed Successfully.")