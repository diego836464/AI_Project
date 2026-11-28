# recommendation_system.py
# Sistema de recomendación simple basado en K-Nearest Neighbors (KNN).
# Código inicial generado con GitHub Copilot y revisado por el autor.

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.neighbors import KNeighborsClassifier

# Dataset de ejemplo: si no existe products.csv, se genera uno sintético
# con tres características numéricas y tres categorías de producto.
try:
    data = pd.read_csv("products.csv")
except FileNotFoundError:
    rng = np.random.default_rng(42)
    n = 300
    label = rng.integers(0, 3, n)
    centros = np.array([[1, 2, 3], [5, 6, 7], [9, 2, 5]])
    X = centros[label] + rng.normal(0, 1.2, (n, 3))
    data = pd.DataFrame(X, columns=["feature1", "feature2", "feature3"])
    data["label"] = label
    data.to_csv("products.csv", index=False)

# Preprocesamiento: selección de características y etiqueta
features = data[["feature1", "feature2", "feature3"]]
labels = data["label"]

# División en conjuntos de entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(
    features, labels, test_size=0.2, random_state=42
)

# Creación y entrenamiento del modelo
model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train, y_train)

# Predicciones y evaluación
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy * 100:.2f}%")


def recommend(product_features):
    """Devuelve la categoría recomendada para un producto."""
    x = pd.DataFrame([product_features], columns=features.columns)
    return model.predict(x)[0]


# Ejemplo de uso
example_product = [1.0, 2.0, 3.0]
recommended_product = recommend(example_product)
print(f"Recommended Product: {recommended_product}")
