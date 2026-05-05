import numpy as np


def newton(func, derivada, x0, max_iteraciones, tolerancia=1e-5):
    i = 1
    aprox_actual = x0   
    while i <= max_iteraciones:
        valor_func = func(aprox_actual)
        valor_derivada = derivada(aprox_actual)
        nueva_aprox = aprox_actual - valor_func / valor_derivada
        error_actual = abs(nueva_aprox - aprox_actual)
        print(f"Iteración {i}: Aproximación = {nueva_aprox}, Error = {error_actual}")

        if error_actual < tolerancia:
            print("¡Convergencia alcanzada!")
            return nueva_aprox

        aprox_actual = nueva_aprox
        i += 1
    print("¡Se alcanzó el número máximo de iteraciones sin encontrar una raíz!")
    return None
# Ejemplo de uso
funcion_x = lambda x: 2*x - np.tan(x) # es la función para la cual queremos encontrar una raíz. En este caso, es una función que combina una función lineal (2*x) con una función trigonométrica (tan(x)). La raíz de esta función es el valor de x para el cual 2*x - tan(x) = 0, lo que implica que 2*x = tan(x).
derivada_x = lambda x: 2 - (1/np.cos(x))**2 #es la fucion derivada de la funcion anterior, es decir, f'(x) = 2 - sec^2(x) = 2 - (1/cos(x))^2. Esta derivada se utiliza en el método de Newton para calcular la siguiente aproximación a la raíz.
raiz = newton(funcion_x, derivada_x, 0.5, 100, 1e-5)
print("Raíz:", raiz)
