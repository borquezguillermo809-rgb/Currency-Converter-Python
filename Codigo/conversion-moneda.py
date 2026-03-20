# Definir el valor del euro y dolar(en un caso real se lo pide de la base de datos)
    
tipo_Cambio_Eur_a_Mex = 20.52
     
tipo_Cambio_Usd_a_Mex = 17.74

# 1 Solicitar al usuario el tipo de Convercion (Euro a Mex o Dolar a Mex)

tipoCambio = input("Seleccione que tipo de cambio realizara Eur/Usd: ")

# 2 Solicitar al usuario el monto a Convertir.

monto = float(input("Ingrese el monto a convertir: "))

# 3 Realizar la Convercion Correspondiente.

if tipoCambio.upper() == "eur":
    resultado = monto * tipo_Cambio_Eur_a_Mex
    print(f"La conversion realizada da un total de {resultado}")
elif tipoCambio.upper() == "usd":
    resultado = monto * tipo_Cambio_Usd_a_Mex
    print(f"La conversion realizada da un total de {resultado}")
else:
    print("El tipo de cambio no esta disponible en este momento!")

# 4 Mostrar el resultado de la Convercion al usuario.