cardapio = [
    {"nome": "Café Expresso", "preco": 5.00, "disponivel": True},
    {"nome": "Cappuccino", "preco": 7.50, "disponivel": False},
]

def cardapio_consultar():
    if not cardapio:
        print("Cardápio vazio.")
        return
    print("=== Cardápio ===")
    for i, item in enumerate(cardapio, 1):
        status = "Disponível" if item["disponivel"] else "Indisponível"
        print(f"{i}. {item['nome']} - R$ {item['preco']:.2f} - {status}")

def cardapio_editar():
    while True:
        print("--- Editar Cardápio ---")
        print("1. Adicionar item")
        print("2. Editar item")
        print("3. Deletar item")
        print("4. Voltar")
        escolha = input("Escolha: ")
        if escolha == "1":
            nome = input("Nome do produto: ")
            try:
                preco = float(input("Preço: R$ "))
            except ValueError:
                print("Preço inválido.")
                continue
            disp = input("Disponível? (s/n): ").lower() == "s"
            cardapio.append({"nome": nome, "preco": preco, "disponivel": disp})
            print("Item adicionado!")
        elif escolha == "2":
            cardapio_consultar()
            try:
                idx = int(input("Número do item para editar: ")) - 1
                if idx < 0 or idx >= len(cardapio):
                    print("Índice inválido.")
                    continue
            except ValueError:
                print("Entrada inválida.")
                continue
            item = cardapio[idx]
            novo_nome = input(f"Nome [{item['nome']}]: ") or item['nome']
            try:
                novo_preco_str = input(f"Preço [{item['preco']}]: R$ ")
                novo_preco = float(novo_preco_str) if novo_preco_str else item['preco']
            except ValueError:
                print("Preço inválido.")
                continue
            disp_str = input(f"Disponível? (s/n) [{'s' if item['disponivel'] else 'n'}]: ").lower()
            if disp_str == 's':
                disp = True
            elif disp_str == 'n':
                disp = False
            else:
                disp = item['disponivel']
            cardapio[idx] = {"nome": novo_nome, "preco": novo_preco, "disponivel": disp}
            print("Item atualizado!")
        elif escolha == "3":
            cardapio_consultar()
            try:
                idx = int(input("Número do item para deletar: ")) - 1
                if idx < 0 or idx >= len(cardapio):
                    print("Índice inválido.")
                    continue
            except ValueError:
                print("Entrada inválida.")
                continue
            removido = cardapio.pop(idx)
            print(f"Item '{removido['nome']}' removido!")
        elif escolha == "4":
            break
        else:
            print("Opção inválida.")
