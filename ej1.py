import math

def funcion(f, a, b, error, pasos):
    if a > b:
        print("El valor de a debe ser menor que el valor de b")
        return
    
    if f(a) * f(b) > 0:
        print("No hay garantía de raíz en el intervalo")
        return
    
    i = 0

    while i < pasos:
        m = (a + b) / 2
        
        if f(m) == 0 or (b - a) / 2 < error:
            print("La raíz es:", m)
            print("Iteraciones usadas:", i+1)
            return m, i+1
        
        if f(a) * f(m) < 0:
            b = m
        else:
            a = m
        
        i += 1
    
    print("Aproximación de la raíz:", m)
    print("Iteraciones usadas:", pasos)
    return m, pasos


def f(x):
    return 2*x - math.tan(x)    
# 1e-5 == 10^-5
raiz, iteraciones = funcion(f, 1, 1.3, 1e-5, 100)

print("Raíz:", raiz)
print("Pasos:", iteraciones)



def f(x):
    return x**3 - 2

r, i = funcion(f, 1, 1.3, 1e-10, 20)
print("Raíz:", r)
print("Iteraciones:", i)


def f(x):
        return 2 + math.cos(math.exp(x) - 2) - math.exp(x)

r, i = funcion(f, 0.5, 1.5, 1e-3, 20)
print("Raíz:", r)
print("Iteraciones:", i)



def f(x):
    return 2 + math.cos(math.exp(x) - 2) - math.exp(x)  
# 1e-5 == 10^-5
raiz, iteraciones = funcion(f, 0.5, 1.5, 1e-3, 100)
print("Raíz ej 4:", raiz)
print("Pasos ej 4:", iteraciones)