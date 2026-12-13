chamados = []

def exibir_menu():
    print('\n------- NEXUSDESK CLI -------')
    print('1. Registrar chamado')
    print('2. Listar chamados')
    print('0. Sair')

def validar_opcao_menu():
    while True:
        opcao = input('\nSelecione uma opção (0-2): ').strip()
        if opcao in ['0', '1', '2']:
            return opcao
        print('\nOpção inválida. Por favor, tente novamente.')

def validar_campo_obrigatorio(mensagem_entrada, mensagem_erro):
    while True:
        valor = input(mensagem_entrada).strip()
        if not valor:
            print(mensagem_erro)
        else:
            return valor

def validar_campo_prioridade():
    print('\nSelecione a prioridade do chamado:')
    print('1. Baixa')
    print('2. Média')
    print('3. Alta')

    while True:
        try:
            prioridade = int(input('\nSelecione a prioridade (1-3): '))
        except ValueError:
            print('\nEntrada inválida. Por favor, insira um número inteiro.')
            continue

        if prioridade == 1:
            return 'Baixa'
        elif prioridade == 2:
            return 'Média'
        elif prioridade == 3:
            return 'Alta'
        else:
            print('\nPrioridade inválida. Tente novamente.')
def registrar_chamado():
    while True:
        chamado = {
            'cliente': validar_campo_obrigatorio('\nInforme o nome do cliente: ', 'O campo cliente é obrigatório. Por favor, insira um nome válido.'),
            'titulo': validar_campo_obrigatorio('\nInforme o título do chamado: ', 'O campo título é obrigatório. Por favor, insira um título válido.'),
            'descricao': validar_campo_obrigatorio('\nInforme a descrição do chamado: ', 'O campo descrição é obrigatória. Por favor, insira uma descrição válida.'),
            'prioridade': validar_campo_prioridade(),
            'status': 'Aberto'
        }
        chamados.append(chamado)
        print('\nRegistrando chamado...')
        print('Chamado registrado com sucesso!')

        while True:
            opcao = input('\nDeseja registrar outro chamado? (S/N): ').strip().lower()
            if opcao == 's':
                break
            elif opcao == 'n':
                return
            else:
                print('\nOpção inválida. Por favor, digite "S" para sim ou "N" para não.')

def listar_chamados():
    if not chamados:
        print('\nNenhum chamado registrado.')
        return

    print('\n------- LISTA DE CHAMADOS -------')
    for chamado in chamados:
        print(f'Cliente: {chamado["cliente"]}')
        print(f'Título: {chamado["titulo"]}')
        print(f'Descrição: {chamado["descricao"]}')
        print(f'Prioridade: {chamado["prioridade"]}')
        print(f'Status: {chamado["status"]}')
        print('-' * 40)
    print(f'\nTotal de chamados registrados: {len(chamados)}')

def main():
    while True:
        exibir_menu()
        opcao = validar_opcao_menu()
        if opcao == '1':
            registrar_chamado()
        elif opcao == '2':
            listar_chamados()
        elif opcao == '0':
            print('\nSaindo do programa...\n')
            break

if __name__ == '__main__':
    main()