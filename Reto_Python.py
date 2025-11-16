# RETO-TEST PYTHON: ENUNCIADOS

# Ejercicio 1: contar_caracteres
def contar_caracteres(texto: str) -> int:
    return len(texto)

print("Ejercicio 1:", contar_caracteres("Hola mundo"))

# Ejercicio 2: calcular_promedio
def calcular_promedio(numeros: list) -> float:
    return sum(numeros) / len(numeros) if numeros else 0

print("Ejercicio 2:", calcular_promedio([10, 20, 30]))

# Ejercicio 3: encontrar_duplicado
def encontrar_duplicado(lista: list):
    vistos = set()
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None

print("Ejercicio 3:", encontrar_duplicado([1, 2, 3, 2, 5]))

# Ejercicio 4: enmascarado_datos
def enmascarado_datos(variable) -> str:
    cadena = str(variable)
    return "#" * (len(cadena) - 4) + cadena[-4:]

print("Ejercicio 4:", enmascarado_datos("123456789"))

# Ejercicio 5: es_anagrama
def es_anagrama(palabra1: str, palabra2: str) -> bool:
    return sorted(palabra1.lower()) == sorted(palabra2.lower())

print("Ejercicio 5:", es_anagrama("roma", "amor"))

# Ejercicio 6: buscar_nombre
def buscar_nombre(lista_nombres: list, nombre: str):
    if nombre in lista_nombres:
        print(f"{nombre} fue encontrado en la lista.")
    else:
        raise ValueError(f"{nombre} no está en la lista.")

buscar_nombre(["Jaime", "Silvia", "Ana"], "Ana")

# Ejercicio 7: fibonacci
def fibonacci(n: int) -> int:
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)

print("Ejercicio 7:", fibonacci(5))

# Ejercicio 8: encontrar_puesto_empleado
def encontrar_puesto_empleado(nombre: str, apellido: str, empleados: list) -> str:
    for emp in empleados:
        if emp['nombre'] == nombre and emp['apellido'] == apellido:
            return emp['puesto']
    return "La persona no trabaja aquí."

empleados = [
    {'nombre': "Juan", 'apellido': "García", 'puesto': "Secretario"},
    {'nombre': "Mabel", 'apellido': "García", 'puesto': "Product Manager"},
    {'nombre': "Isabel", 'apellido': "Martín", 'puesto': "CEO"}
]
print("Ejercicio 8:", encontrar_puesto_empleado("Isabel", "Martín", empleados))

# Ejercicio 9: cubo_numero
cubo_numero = lambda x: x**3
print("Ejercicio 9:", cubo_numero(3))

# Ejercicio 10: resto_division
resto_division = lambda a, b: a % b
print("Ejercicio 10:", resto_division(10, 3))

# Ejercicio 11: numeros_pares
lista_numeros = [24, 56, 2.3, 19, -1, 0]
numeros_pares = list(filter(lambda x: isinstance(x, int) and x % 2 == 0, lista_numeros))
print("Ejercicio 11:", numeros_pares)

# Ejercicio 12: numeros_suma
numeros_suma = list(map(lambda x: x + 3, lista_numeros))
print("Ejercicio 12:", numeros_suma)

# Ejercicio 13: sumar_listas
lista_numeros_1 = [1, 4, 5, 6 , 7 , 7]
lista_numeros_2 = [3, 11, 34, 56]
sumar_listas = list(map(lambda x, y: x + y, lista_numeros_1, lista_numeros_2))
print("Ejercicio 13:", sumar_listas)

# Ejercicio 14: Clase Arbol
class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self, posicion: int):
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)

    def info_arbol(self):
        return {
            "tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": self.ramas
        }

arbol = Arbol()
arbol.crecer_tronco()
arbol.nueva_rama()
arbol.crecer_ramas()
arbol.nueva_rama()
arbol.nueva_rama()
arbol.quitar_rama(2)
print("Ejercicio 14:", arbol.info_arbol())

# Ejercicio 15: Clase UsuarioBanco
class UsuarioBanco:
    def __init__(self, nombre: str, saldo: float, cuenta_corriente: bool):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad: float):
        if cantidad > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= cantidad

    def transferir_dinero(self, otro_usuario, cantidad: float):
        if cantidad > otro_usuario.saldo:
            raise ValueError("El usuario no tiene suficiente saldo")
        otro_usuario.saldo -= cantidad
        self.saldo += cantidad

    def agregar_dinero(self, cantidad: float):
        self.saldo += cantidad

alice = UsuarioBanco("Alicia", 100, True)
bob = UsuarioBanco("Bob", 50, True)
alice.agregar_dinero(20)
alice.transferir_dinero(bob, 80)
alice.retirar_dinero(50)
print("Ejercicio 15:", alice.saldo, bob.saldo)

# Ejercicio 16: procesar_texto
def contar_palabras(texto: str) -> dict:
    palabras = texto.split()
    return {palabra: palabras.count(palabra) for palabra in set(palabras)}

def reemplazar_palabras(texto: str, palabra_original: str, palabra_nueva: str) -> str:
    return texto.replace(palabra_original, palabra_nueva)

def eliminar_palabra(texto: str, palabra: str) -> str:
    return texto.replace(palabra, "")

def procesar_texto(texto: str, opcion: str, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, *args)
    elif opcion == "eliminar":
        return eliminar_palabra(texto, *args)
    else:
        raise ValueError("Opción no válida")

texto = "Este es un ejemplo de texto. Este texto contiene palabras repetidas."
print("Ejercicio 16 - contar:", procesar_texto(texto, "contar"))
print("Ejercicio 16 - reemplazar:", procesar_texto(texto, "reemplazar", "texto", "relato"))
print("Ejercicio 16 - eliminar:", procesar_texto(texto, "eliminar", "ejemplo"))