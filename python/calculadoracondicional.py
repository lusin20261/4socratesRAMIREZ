print("MI CALCULADORAAAAAAAAAAAA")
print("=========================")

while True:
    print("")
    print("¿Que operacion deseas realizar?")
    print("1.suma")
    print("2.resta")
    print("3.multiplicacion")
    print("4.division")
    print("5.salir")
    print("............................")

    opcion = input("elige una opcion: ")

    if opcion == "1":
        num1 = input("ingresa el primer numero: ")  
        num1 = int(num1)
        num2 = input("ingresa el segundo numero: ")
        num2 = int(num2)
        num3 = input("ingresa el tercer numero") 
        num3 = int(num3) 
        num4 = input("ingresa el cuarto numero") 
        num4 = int(num4 )  
        print("el resultado de la multiplicacion es:" ,num3*num2)

    elif opcion == "2": 
        num1 = input("ingresa el primer numero")   
        num1 = int(num1 )   
        num2 = input("ingresa el segundo numero") 
        num2 = int(num2) 
        num3 = input("ingresa el tercer numero") 
        num3 = int(num3 ) 
        num4 = input("ingresa el cuarto numero")
        num4 = int(num4) 
        print("el resultado de la division es: ",num1/num4)     

    elif opcion == "3": 
        num1 = input("ingresa el primer numero")  
        num1 = int(num1) 
        num2 = input("ingresa el cuarto numero") 
        num2 = int(num2 )
        num3 = input("ingresa el tercer numero") 
        num3 = int(num3) 
        num4 = input("ingresa el cuarto numero") 
        num4 = int(num4)
        print("el resultado de la suma es: ",num4+num3)

    elif opcion == "4":
        num1 = input("ingresa el primer numero")   
        num1 = int(num1) 
        num2 = input("ingresa el segundo numero") 
        num2 = int(num2) 
        num3 = input("ingresa el tercer numero") 
        num3 = int(num3) 
        num4 = input("ingresa el cuarto numero") 
        num4 = int(num4)
        print("el resultado de la resta es:",num4-num1)

    elif opcion =="5":     
        print("gracias por usar la calculadora")
        break 

    else: 
        print("#opcion incorrecta.intente nuevamente.") 

print("===============================") 
print("      !HASTA PRONTO BYE¡") 
print("===============================")        