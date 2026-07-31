# Programa 4: Salario Neto

def calcular_salario_neto():

    print("Cálculo de salario neto")

    try:
        # Solicitamos los datos al usuario
        salario_bruto = float(input("Ingresa el salario bruto mensual: $"))
        porcentaje_impuestos = float(input("Ingresa el porcentaje de impuestos (solo números, ej. 16): "))
        deducciones = float(input("Ingresa el total de otras deducciones: $"))

        # Hacemos los cálculos
        retencion_impuestos = salario_bruto * (porcentaje_impuestos / 100)
        salario_neto = salario_bruto - retencion_impuestos - deducciones

        # Imprimimos los resultados
        print("\nNÓMINA DE PAGO:")
        print(f"Salario Bruto: ${salario_bruto:.2f}")
        print(f"Impuestos Retenidos ({porcentaje_impuestos}%): ${retencion_impuestos:.2f}")
        print(f"Otras Deducciones: ${deducciones:.2f}")
        print("--------------------------------")
        print(f"Salario Neto a Recibir: ${salario_neto:.2f}\n")

    # Si hay un error, se mostrará este mensaje
    except ValueError:
        print("Error: Por favor ingresa valores numéricos válidos.\n")


# Solo ejecuta la función si el archivo es ejecutado directamente
if __name__ == "__main__":
    calcular_salario_neto()
