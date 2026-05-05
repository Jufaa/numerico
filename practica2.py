import numpy as np

# Ejercicio 1
hora = [10, 11] # como nos pide 10 30 usamos lo cerca nomas
viajeros = [21, 9]
coef = np.polyfit(hora, viajeros, 1) # grado 1
p = np.poly1d(coef)
print(p(10.5))

#b
#cuadratica nos piden 3 puntos
hora = [9, 10, 11]
viajeros = [35, 21, 9]
coef = np.polyfit(hora, viajeros, 1) # grado 1
p = np.poly1d(coef)
print(p(10.5))


#ejercicio 2

funcion = lambda x: np.log(x + 1)
#grado 1
x = [0, 0.6] # agarramos estos porque log(1.6) es 0.20
y = [funcion(xi) for xi in x]
coef = np.polyfit(x, y, 1) # grado 1
p = np.poly1d(coef)
errorAbsoluto1 = (funcion(0.45) - p(0.45))
print(p(0.45))
print(errorAbsoluto1)
#grado 2
x = [0, 0.6, 0.9]
y = [funcion(xi) for xi in x]
coef = np.polyfit(x, y, 2) # grado 2
p = np.poly1d(coef)
errorAbsoluto2 = (funcion(0.45) - p(0.45))
print(p(0.45))
print(errorAbsoluto2)



#ejercicio 3
import numpy as np

def diferencias_divididas_regresivas(x, y):
    n = len(x)
    # Creamos la tabla (matriz) llena de ceros
    F = np.zeros((n, n))
    F[:,0] = y
    
    # Llenamos la tabla de diferencias divididas
    for j in range(1, n):
        for i in range(n - j):
            F[i, j] = (F[i+1, j-1] - F[i, j-1]) / (x[i+j] - x[i])
            
    # Los coeficientes para el polinomio de Newton regresivo
    # están en la diagonal inferior de la tabla
    coeficientes = [F[n - 1 - j, j] for j in range(n)]
    return coeficientes, F

def evaluar_newton_regresivo(x_eval, x_data, coef):
    n = len(x_data)
    suma = coef[0] 
    producto = 1.0
    for i in range(1, n):
        producto *= (x_eval - x_data[n - i])
        suma += coef[i] * producto
    return suma

def mostrar_polinomio_regresivo(x_data, coef):
    """Esta función arma la ecuación del polinomio como texto para que la copies"""
    n = len(x_data)
    polinomio = f"{coef[0]:.5f}"
    terminos_x = ""
    
    for i in range(1, n):
        # Vamos tomando los puntos de x de atrás hacia adelante
        xi = x_data[n - i]
        terminos_x += f"(x - {xi})"
        
        # Agregamos el coeficiente con su signo correspondiente
        if coef[i] >= 0:
            polinomio += f" + {coef[i]:.5f} * {terminos_x}"
        else:
            polinomio += f" - {abs(coef[i]):.5f} * {terminos_x}"
            
    return polinomio

# ==========================================
# Inciso A) Grado 4
# ==========================================
print("--- INCISO A (Grado 4) ---")
x_a = [0.0, 0.1, 0.3, 0.6, 1.0]
y_a = [-6.00000, -5.89483, -5.65014, -5.17788, -4.28172]

coef_a, tabla_a = diferencias_divididas_regresivas(x_a, y_a)
print("Coeficientes de Newton (c0, c1, c2, c3, c4):")
for i, c in enumerate(coef_a):
    print(f"c{i} = {c:.5f}")

print("\nPolinomio construido:")
print(f"P4(x) = {mostrar_polinomio_regresivo(x_a, coef_a)}\n")

# ==========================================
# Inciso B) Grado 5 (Agregando el nuevo punto)
# ==========================================
print("--- INCISO B (Grado 5) ---")
x_b = x_a + [1.1]
y_b = y_a + [-3.99583]

coef_b, tabla_b = diferencias_divididas_regresivas(x_b, y_b)
print("Coeficientes de Newton (c0, c1, c2, c3, c4, c5):")
for i, c in enumerate(coef_b):
    print(f"c{i} = {c:.5f}")

print("\nPolinomio construido:")
print(f"P5(x) = {mostrar_polinomio_regresivo(x_b, coef_b)}")
