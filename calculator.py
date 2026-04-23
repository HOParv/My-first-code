def sumar(a, b):
    return a + b
def dividir(a, b):
    return a / b
def multiplicar(a, b):
    return a * b
def resta(a, b):
    return a - b
while True:
    print ("introduzca la operación deseado")
    print ("1=suma4")
    print ("2=restar")
    print ("3=multiplicar")
    print ("4=dividir")
    print ("5=salir")

    opción = input("elige una opción")

    if opción == "3":
        print("adiós")
        break
    if opción in ["1", "2"]:
        num1 = float(input("ingrese el primer numero"))
        num2 = float(input("ingrese el segundo numero"))

        if opción == "1":
            print(f"Resultado de la suma {sumar(num1, num2)}")
        elif opción == "2":
            print(f"Resultado de la resta {resta(num1, num2)}")
    else:
        print("ingrese no valido")
# CODED BY XERO        
