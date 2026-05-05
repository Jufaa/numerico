import numpy as np

def biseccion(func, a, b, max_iteraciones, tolerancia=1e-5):

    iteracion_actual = 1;
    valor_fa = func(a)

    while iteracion_actual <= max_iteraciones:
        punto_medio = (a + b) / 2
        valor_fc = func(punto_medio)
        print(f"Iteración {iteracion_actual}: a={a}, b={b}, c={punto_medio}, f(c)={valor_fc}")


        if valor_fc == 0 or (b-a) / 2 < tolerancia:
            print("¡Se encontró una raíz exacta!")
            return punto_medio

    i = i + 1

    if valor_fa * valor_fc > 0:
         a = punto_medio
         valor_fa = valor_fc
    else:
         b = punto_medio

    print("¡Se alcanzó el número máximo de iteraciones sin encontrar una raíz!")
    return None


# Ejemplo de uso
funcion_x = lambda x: 2*x - np.tan(x)

#1e-5 significa 10^-5, es decir, una tolerancia de 0.00001. Esto indica que el método de bisección se detendrá cuando la longitud del intervalo [a, b] sea menor que esta tolerancia, lo que implica que se ha encontrado una raíz con una precisión aceptable.
raiz = biseccion(funcion_x, 0, 1, 100, 1e-5)