import estoque
import clientes
import cardapio
import comandas

#Menu inicial para escolher a funcionalidade desejada

def submenu(modulo_nome):
    while True:
        print(f"--- {modulo_nome} ---")
        print("1. Consultar")
        print("2. Editar")
        print("3. Voltar")
        escolha = input("Escolha: ")

        if escolha == "1":
            if modulo_nome == "Estoque":
                estoque.estoque_consultar()
            elif modulo_nome == "Clientes":
                clientes.clientes_consultar()
            elif modulo_nome == "Cardápio":
                cardapio.cardapio_consultar()
            elif modulo_nome == "Comandas":
                comandas.comandas_consultar()
        elif escolha == "2":
            if modulo_nome == "Estoque":
                estoque.estoque_editar()
            elif modulo_nome == "Clientes":
                clientes.clientes_editar()
            elif modulo_nome == "Cardápio":
                cardapio.cardapio_editar()
            elif modulo_nome == "Comandas":
                comandas.comandas_editar()
        elif escolha == "3":
            break
        else:
            print("Opção inválida.")
            
def main():
    while True:
        print("=== Coffee Shop Tia Rosa ===")
        print("1. Estoque")
        print("2. Clientes")
        print("3. Cardápio")
        print("4. Comandas")
        print("5. Sair")
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            submenu("Estoque")
        elif escolha == "2":
            submenu("Clientes")
        elif escolha == "3":
            submenu("Cardápio")
        elif escolha == "4":
            submenu("Comandas")
        elif escolha == "5":
            print("Saindo...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
