## resta
from src.operaciones.resta import resta

resultado_resta=resta(5,3)

print("El resultado de la resta es:", resultado_resta)

## suma
from src.operaciones.suma import suma

resultado_suma=suma(5,3)

print("El resultado de la suma es:", resultado_suma)

## contar vocales
from src.utilidades.contar_vocales import contar_vocales

resultado_vocales=contar_vocales("hola noemy")

print("El resultado de contar vocales es:", resultado_vocales)

## mayor que
from src.utilidades.mayor_que import mayor_edad

edad = int(input("Ingrese su edad: "))

resultado = mayor_edad(edad)

print("El resultado es:", resultado)
    