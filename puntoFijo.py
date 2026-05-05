import math

def punto_fijo(g, p0, tol, max_iter):
    i = 1   
    aprox_actual = p0

    while i <= max_iter:
        nueva_aprox = g(aprox_actual)  # Paso 2
        error_actual = abs(nueva_aprox - aprox_actual)  # Paso 3
        print(f"Iteración {i}: Aproximación = {nueva_aprox}, Error = {error_actual}")  # Paso 4
        if error_actual < tol:  # Paso 5
            print("¡Convergencia alcanzada!")
            return nueva_aprox, i  # Paso 6
        aprox_actual = nueva_aprox  # Paso 8
        i += 1      
    
    return None, max_iter  # Paso 7

def g(x):
    return (x + 1)**(1/3)

p0 = 1.5
tol = 1e-5
max_iter = 100

raiz, iteraciones = punto_fijo(g, p0, tol, max_iter)

print("Raíz:", raiz)
print("Iteraciones:", iteraciones)