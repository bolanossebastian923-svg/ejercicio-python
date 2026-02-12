A = "contactos.txt"
while True:
    print("\n1.Agregar  2.Consultar  3.Listar  4.Salir")
    op = input("Opción: ")
    if op == "1":
        id = input("ID: ")
        n = input("Nombre: ")
        a = input("Apellido: ")
        c = input("Correo: ")
        g = input("Género: ")
        open(A,"a").write(f"{id},{n},{a},{c},{g}\n")
    elif op == "2":
        b = input("Buscar ID: ")
        try:
            for l in open(A):
                d = l.strip().split(",")

                if d[0] == b:
                    print(d)
        except:
            print("No hay datos")
    elif op == "3":
        try:
            for l in open(A):
                print(l.strip())
        except:
            print("No hay datos")
    elif op == "4":
        break
