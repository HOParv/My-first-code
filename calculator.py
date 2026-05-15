def sumar(a, b):
    return a + b
def dividir(a, b):
    return a / b
def multiplicar(a, b):
    return a * b
def resta(a, b):
    return a - b
while True:
    print ("\033[31mCALCULADORA BY XERO\033[0m")
    print ("\033[32mintroduzca la operación deseado")
    print ("1=sumar")
    print ("2=restar")
    print ("3=multiplicar")
    print ("4=dividir")
    print ("5=salir\033[0m")

    opción = input("\033[34melija una opción\033[0m")

    if opción == "5":
        print("adiós")
        break
    if opción in ["1", "2", "3", "4", "5"]:
        num1 = float(input("ingrese el primer número"))
        num2 = float(input("ingrese el segundo número"))

        if opción == "1":
            print(f"\033[35mResultado de la suma {sumar(num1, num2)}")
        elif opción == "2":
            print(f"Resultado de la resta {resta(num1, num2)}")
        elif opción == "3":
            print(f"Resultado de la multiplicacion {multiplicar(num1, num2)}")
        elif opción =="4":
            print(f"Resultado de la division\033[0m {dividir(num1, num2)}")
    else:
        print("ingrese no valido")
# CODED BY XERO        
