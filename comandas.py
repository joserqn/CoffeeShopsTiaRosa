comandas = [
    {"cliente": "João", "itens": [{"nome": "Café Expresso", "quantidade": 2, "preco": 5.00}]},
]

def comandas_consultar():
    if not comandas:
        print("Nenhuma comanda cadastrada.")
        return
    print("=== Comandas ===")
    for i, c in enumerate(comandas, 1):
        print(f"{i}. Cliente: {c['cliente']}")
        total = 0
        for item in c["itens"]:
            subtotal = item["quantidade"] * item["preco"]
            total += subtotal
            print(f"    - {item['nome']} x{item['quantidade']} - R$ {subtotal:.2f}")
        print(f"    Total: R$ {total:.2f}")

def comandas_editar():
    while True:
        print("--- Editar Comandas ---")
        print("1. Adicionar comanda")
        print("2. Editar comanda")
        print("3. Deletar comanda")
        print("4. Voltar")
        escolha = input("Escolha: ")

        if escolha == "1":
            cliente = input("Nome do cliente: ")
            itens = []
            while True:
                nome_produto = input("Nome do produto (Enter para terminar): ")
                if nome_produto == "":
                    break
                try:
                    quantidade = int(input("Quantidade: "))
                    preco = float(input("Preço unitário: R$ "))
                except ValueError:
                    print("Quantidade ou preço inválido.")
                    continue
                itens.append({"nome": nome_produto, "quantidade": quantidade, "preco": preco})
            comandas.append({"cliente": cliente, "itens": itens})
            print("Comanda adicionada!")
        elif escolha == "2":
            comandas_consultar()
            try:
                idx = int(input("Número da comanda para editar: ")) - 1
                if idx < 0 or idx >= len(comandas):
                    print("Número inválido.")
                    continue
            except ValueError:
                print("Entrada inválida.")
                continue

            cliente = input(f"Nome do cliente [{comandas[idx]['cliente']}]: ") or comandas[idx]['cliente']
            itens = comandas[idx]["itens"][:]

            while True:
                print("Itens da comanda:")
                for i, item in enumerate(itens, 1):
                    subtotal = item["quantidade"] * item["preco"]
                    print(f"{i}. {item['nome']} x{item['quantidade']} - R$ {subtotal:.2f}")
                print("a. Adicionar item")
                print("r. Remover item")
                print("s. Salvar e voltar")
                opc = input("Escolha: ").lower()
                if opc == "a":
                    nome_prod = input("Nome do produto: ")
                    try:
                        qtd = int(input("Quantidade: "))
                        preco = float(input("Preço unitário: R$ "))
                    except ValueError:
                        print("Quantidade ou preço inválido.")
                        continue
                    itens.append({"nome": nome_prod, "quantidade": qtd, "preco": preco})
                elif opc == "r":
                    try:
                        rem_idx = int(input("Número do item para remover: ")) - 1
                        if rem_idx < 0 or rem_idx >= len(itens):
                            print("Índice inválido.")
                            continue
                    except ValueError:
                        print("Entrada inválida.")
                        continue
                    removido = itens.pop(rem_idx)
                    print(f"Item '{removido['nome']}' removido.")
                elif opc == "s":
                    break
                else:
                    print("Opção inválida.")
            comandas[idx] = {"cliente": cliente, "itens": itens}
            print("Comanda atualizada!")
        elif escolha == "3":
            comandas_consultar()
            try:
                idx = int(input("Número da comanda para deletar: ")) - 1
                if idx < 0 or idx >= len(comandas):
                    print("Número inválido.")
                    continue
            except ValueError:
                print("Entrada inválida.")
                continue
            removido = comandas.pop(idx)
            print(f"Comanda do cliente '{removido['cliente']}' removida!")
        elif escolha == "4":
            break
        else:
            print("Opção inválida.")
