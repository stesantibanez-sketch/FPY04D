def menu():
    while True:
        print("---MENU PRINCIPAL---")
        print("1.-Saludo.")
        print("2.-Despedida.")
        try:
            opcion = int(input("ingrese una opcion."))
            match opcion:
                case 1:
                    print("buenas!")
                case 2:
                    print("hasta luego!")
                    break
                case _:
                    print("solo habian dos opciones :c")
        except ValueError:
            print("opcion no valida, ingrese una opcion valida entre el 1 al 2.")
menu()