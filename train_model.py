from sklearn.datasets import load_iris 
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
import joblib


# loading datasets
iris = load_iris()

x = iris.data
y = iris.target

# spliting dataset into training and test
x_train , x_test, y_train , y_test = train_test_split(x, y, test_size = 0.25 , random_state = 42)

# create model
model = KNeighborsClassifier(n_neighbors = 3)

# train model
model.fit(x_train, y_train)

# predicting on test data
y_predict = model.predict(x_test)

# calculating accuracy
accuracy = accuracy_score(y_test, y_predict)

print(f"Accuracy:{accuracy * 100:.2f} %")

# saving trained model
joblib.dump(model, "app/iris.pkl")

print("model saved succesfully")