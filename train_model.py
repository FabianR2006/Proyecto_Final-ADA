import json
import numpy as np
import tensorflow as tf

#Cargar el dataset desde dataset.json
with open("dataset.json", "r", encoding="utf-8") as f:
    data = json.load(f)

X = []
y = []

label_to_index = {
    "O(1)": 0,
    "O(log n)": 1,
    "O(n)": 2,
    "O(n log n)": 3,
    "O(n^2)": 4,
    "O(2^n)": 5
}

#Extraer los features y la etiqueta
for d in data:
    features = d["features"]  
    X.append(features)
    y.append(label_to_index[d["label"]])

#los convierte en arreglos de numpy
X = np.array(X, dtype=float)
y = np.array(y)

# Normalización de datos
X_mean = X.mean(axis=0)
X_std = X.std(axis=0) + 1e-8

np.save("x_mean.npy", X_mean)
np.save("x_std.npy", X_std)

X_norm = (X - X_mean) / X_std

# Construcción de la red neuronal
model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(11,)),
    tf.keras.layers.Dense(32, activation="relu"),
    tf.keras.layers.Dense(32, activation="relu"),
    tf.keras.layers.Dense(6, activation="softmax")
])

#compilamos el modelo
model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

# ENTRENAMIENTO REAL
model.fit(X_norm, y, epochs=500, batch_size=8, verbose=1)

model.save("nn_complexity_model.keras")

print("Entrenamiento completado y modelo guardado correctamente.")


