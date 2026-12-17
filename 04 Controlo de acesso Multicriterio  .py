departamento = int(input("Introduza o código do departamento: "))
nivel = int(input("Introduza o nível de autorização (1 a 5): "))
turno = input("Introduza o turno (M, T ou N): ").upper()

# Verificação dos dados
if nivel < 1 or nivel > 5:
    print("Acesso recusado: nível de autorização inválido.")

elif turno not in ["M", "T", "N"]:
    print("Acesso recusado: turno inválido.")

# Condições de acesso
elif nivel == 5:
    print("Acesso permitido: autorização máxima.")

elif nivel == 3 or nivel == 4:
    if turno == "M" or turno == "T":
        print("Acesso permitido.")

    else:
        print("Acesso recusado: níveis 3 e 4 só são permitidos nos turnos M ou T.")

elif nivel == 2:
    if turno == "M" and departamento % 2 == 0:
        print("Acesso permitido.")
    elif turno != "M":
        print("Acesso recusado: nível 2 só é permitido no turno M.")
    else:
        print("Acesso recusado: código do departamento deve ser par.")

else:
    print("Acesso recusado: nível de autorização insuficiente.")