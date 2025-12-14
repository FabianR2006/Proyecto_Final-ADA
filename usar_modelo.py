import sys
import numpy as np
import tensorflow as tf
import re

#  Función para cargar el contenido del archivo .py
def cargar_codigo(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

#EXTRACTOR DE FEATURES DEL CÓDIGO
def extraer_features(codigo):
    lineas = codigo.split("\n")

    # Tamaño del código y número de líneas
    longitud = len(codigo)
    num_lineas = len(lineas)

    # Contadores básicos
    num_for = 0
    num_while = 0
    num_if = codigo.count("if ")
    num_else = codigo.count("else")
    
    # Contadores de ciclos anidados
    nested_for = 0
    nested_while = 0

    # Pila para detectar indentación (anidamiento)
    indent_stack = []

    # Analizamos línea por línea
    for linea in lineas:
        stripped = linea.strip()
        indent = len(linea) - len(stripped)

        # FOR
        if stripped.startswith("for "):
            num_for += 1

            # si el indent es mayor, significa que está anidado
            for old_indent, tipo in indent_stack:
                if indent > old_indent and tipo == "for":
                    nested_for += 1

            indent_stack.append((indent, "for"))

        # WHILE
        if stripped.startswith("while "):
            num_while += 1

            for old_indent, tipo in indent_stack:
                if indent > old_indent and tipo == "while":
                    nested_while += 1

            indent_stack.append((indent, "while"))

    # Recursión real
    func_names = re.findall(r"def (\w+)", codigo)
    num_recursion = 0
    for fn in func_names:
        # Cada vez que la función se llama a sí misma
        num_recursion += codigo.count(fn + "(") - 1

    # Keywords especiales
    # O(log n) → binary search, divide, bisect
    # O(n log n) → sort, merge, sorted
    keywords_log = ["binary", "bisect", "divide"]
    keywords_sort = ["sort", "sorted", "merge"]

    log_kw = int(any(k in codigo.lower() for k in keywords_log))
    sort_kw = int(any(k in codigo.lower() for k in keywords_sort))

    # Devolvemos vector de 11 características
    return [
        longitud,
        num_lineas,
        num_for,
        num_while,
        num_if,
        num_else,
        num_recursion,
        nested_for,
        nested_while,
        log_kw,
        sort_kw
    ]


#  Cargar modelo entrenado

model = tf.keras.models.load_model("nn_complexity_model.keras")
X_mean = np.load("x_mean.npy")
X_std = np.load("x_std.npy")

classes = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)", "O(2^n)"]

#  Analizar archivo

archivo = sys.argv[1]
codigo = cargar_codigo(archivo)

features = np.array([extraer_features(codigo)], dtype=float)

# Normalización
features_norm = (features - X_mean) / X_std

# Predicción
pred = model.predict(features_norm)[0]
clase = classes[np.argmax(pred)]

print("=====================================")
print(" Notación asintótica estimada:", clase)
print("=====================================")



