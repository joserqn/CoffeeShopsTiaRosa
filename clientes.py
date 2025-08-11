clientes = [
    {"nome": "João", "contato": "joao@email.com", "pontos": 10},
    {"nome": "Maria", "contato": "maria@email.com", "pontos": 5},
]

def clientes_consultar():
    if not clientes:
        print("Nenhum cliente cadastrado.")
        return
    print("=== Clientes ===")
    for i, c in enumerate(clientes, 1):
        print(f"{i}. {c['nome']} - Contato: {c['contato']} - Pontos: {c['pontos']}")

def clientes_editar():
    while True:
        print("--- Editar Clientes ---")
        print("1. Adicionar cliente")
        print("2. Editar cliente")
        print("3. Deletar cliente")
        print("4. Voltar")
        escolha = input("Escolha: ")
        if escolha == "1":
            nome = input("Nome do cliente: ")
            contato = input("Contato do cliente: ")
            try:
                pontos = int(input("Pontos disponíveis: "))
            except ValueError:
                pontos = 0
            clientes.append({"nome": nome, "contato": contato, "pontos": pontos})
            print("Cliente adicionado!")
        elif escolha == "2":
            clientes_consultar()
            try:
                idx = int(input("Número do cliente para editar: ")) - 1
                if idx < 0 or idx >= len(clientes):
                    print("Índice inválido.")
                    continue
            except ValueError:
                print("Entrada inválida.")
                continue
            cliente = clientes[idx]
            novo_nome = input(f"Nome [{cliente['nome']}]: ") or cliente['nome']
            novo_contato = input(f"Contato [{cliente['contato']}]: ") or cliente['contato']
            try:
                novos_pontos_str = input(f"Pontos [{cliente['pontos']}]: ")
                novos_pontos = int(novos_pontos_str) if novos_pontos_str else cliente['pontos']
            except ValueError:
                novos_pontos = cliente['pontos']
            clientes[idx] = {"nome": novo_nome, "contato": novo_contato, "pontos": novos_pontos}
            print("Cliente atualizado!")
        elif escolha == "3":
            clientes_consultar()
            try:
                idx = int(input("Número do cliente para deletar: ")) - 1
                if idx < 0 or idx >= len(clientes):
                    print("Índice inválido.")
                    continue
            except ValueError:
                print("Entrada inválida.")
                continue
            removido = clientes.pop(idx)
            print(f"Cliente '{removido['nome']}' removido!")
        elif escolha == "4":
            break
        else:
            print("Opção inválida.")
