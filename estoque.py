estoque = [
    {"nome": "Café em grão", "quantidade": 10, "unidade": "kg"},
    {"nome": "Leite", "quantidade": 20, "unidade": "L"},
]

def estoque_consultar():
    if not estoque:
        print("Estoque vazio.")
        return
    print("=== Estoque ===")
    for i, item in enumerate(estoque, 1):
        print(f"{i}. {item['nome']} - {item['quantidade']} {item['unidade']}")

def estoque_editar():
    while True:
        print("--- Editar Estoque ---")
        print("1. Adicionar item")
        print("2. Editar item")
        print("3. Deletar item")
        print("4. Voltar")
        escolha = input("Escolha: ")
        if escolha == "1":
            nome = input("Nome do ingrediente/item: ")
            try:
                qtd = float(input("Quantidade: "))
            except ValueError:
                print("Quantidade inválida.")
                continue
            un = input("Unidade (kg, L, un, etc.): ")
            estoque.append({"nome": nome, "quantidade": qtd, "unidade": un})
            print("Ingrediente adicionado!")
        elif escolha == "2":
            estoque_consultar()
            try:
                idx = int(input("Número do item para editar: ")) - 1
                if idx < 0 or idx >= len(estoque):
                    print("Índice inválido.")
                    continue
            except ValueError:
                print("Entrada inválida.")
                continue
            item = estoque[idx]
            novo_nome = input(f"Nome [{item['nome']}]: ") or item['nome']
            try:
                nova_qtd_str = input(f"Quantidade [{item['quantidade']}]: ")
                nova_qtd = float(nova_qtd_str) if nova_qtd_str else item['quantidade']
            except ValueError:
                print("Quantidade inválida.")
                continue
            nova_un = input(f"Unidade [{item['unidade']}]: ") or item['unidade']
            estoque[idx] = {"nome": novo_nome, "quantidade": nova_qtd, "unidade": nova_un}
            print("Ingrediente atualizado!")
        elif escolha == "3":
            estoque_consultar()
            try:
                idx = int(input("Número do item para deletar: ")) - 1
                if idx < 0 or idx >= len(estoque):
                    print("Índice inválido.")
                    continue
            except ValueError:
                print("Entrada inválida.")
                continue
            removido = estoque.pop(idx)
            print(f"Ingrediente '{removido['nome']}' removido!")
        elif escolha == "4":
            break
        else:
            print("Opção inválida.")
