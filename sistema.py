def fazer_checkin(registros, nome):
    nome = nome.strip()

    if not nome or registros.get(nome) == "dentro":
        return False

    registros[nome] = "dentro"
    return True


def fazer_checkout(registros, nome):
    nome = nome.strip()

    if registros.get(nome) != "dentro":
        return False

    registros[nome] = "fora"
    return True


def listar_presentes(registros):
    presentes = [nome for nome, situacao in registros.items() if situacao == "dentro"]
    return sorted(presentes)


def main():
    registros = {}

    while True:
        print("\n=== SISTEMA DE CHECK-IN E CHECK-OUT ===")
        print("1 - Fazer check-in")
        print("2 - Fazer check-out")
        print("3 - Listar pessoas presentes")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            nome = input("Nome: ")
            if fazer_checkin(registros, nome):
                print("Check-in realizado com sucesso!")
            else:
                print("Não foi possível realizar o check-in.")

        elif opcao == "2":
            nome = input("Nome: ")
            if fazer_checkout(registros, nome):
                print("Check-out realizado com sucesso!")
            else:
                print("Não foi possível realizar o check-out.")

        elif opcao == "3":
            presentes = listar_presentes(registros)
            if presentes:
                print("Pessoas presentes:")
                for nome in presentes:
                    print(f"- {nome}")
            else:
                print("Nenhuma pessoa presente.")

        elif opcao == "4":
            print("Programa encerrado.")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
