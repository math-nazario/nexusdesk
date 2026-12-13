chamados = []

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
            prioridade = int(input('Selecione a prioridade (1-3): '))
        except ValueError:
            print('Entrada inválida. Por favor, insira um número inteiro.')
            continue

        if prioridade == 1:
            return 'Baixa'
        elif prioridade == 2:
            return 'Média'
        elif prioridade == 3:
            return 'Alta'
        else:
            print('Prioridade inválida. Tente novamente.')
def registrar_chamado():
    while True:
        chamado = {
            'cliente': validar_campo_obrigatorio('Informe o nome do cliente: ', 'O campo cliente é obrigatório. Por favor, insira um nome válido.'),
            'titulo': validar_campo_obrigatorio('Informe o título do chamado: ', 'O campo título é obrigatório. Por favor, insira um título válido.'),
            'descricao': validar_campo_obrigatorio('Informe a descrição do chamado: ', 'O campo descrição é obrigatória. Por favor, insira uma descrição válida.'),
            'prioridade': validar_campo_prioridade(),
            'status': 'Aberto'
        }
        chamados.append(chamado)
        print('\nRegistrando chamado...')
        print('Chamado registrado com sucesso!\n')

        while True:
            opcao = input('Deseja registrar outro chamado? (S/N): ').strip().lower()
            if opcao == 's':
                break
            elif opcao == 'n':
                return
            else:
                print('Opção inválida. Por favor, digite "S" para sim ou "N" para não.')

def listar_chamados():
    if not chamados:
        print('Nenhum chamado registrado.')
        return

    print('\n------- LISTA DE CHAMADOS -------')
    for chamado in chamados:
        print(f'Cliente: {chamado["cliente"]}')
        print(f'Título: {chamado["titulo"]}')
        print(f'Descrição: {chamado["descricao"]}')
        print(f'Prioridade: {chamado["prioridade"]}')
        print(f'Status: {chamado["status"]}')
        print('-' * 40)
    print(f'Total de chamados registrados: {len(chamados)}')

print('=' * 40)
print('         NEXUSDESK CLI')
print('=' * 40)

registrar_chamado()
listar_chamados()