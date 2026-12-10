status = 'Aberto'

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

print('=' * 40)
print('         NEXUSDESK CLI')
print('=' * 40)

cliente = validar_campo_obrigatorio('Informe o nome do cliente: ', 'O campo cliente é obrigatório. Por favor, insira um nome válido.')
titulo = validar_campo_obrigatorio('Informe o título do chamado: ', 'O campo título é obrigatório. Por favor, insira um título válido.')
descricao = validar_campo_obrigatorio('Informe a descrição do chamado: ', 'O campo descrição é obrigatório. Por favor, insira uma descrição válida.')

prioridade = validar_campo_prioridade()

print('\nRegistrando chamado...')
print('Chamado registrado com sucesso!\n')

print ('------- RESUMO DO CHAMADO -------')
print(f'Cliente: {cliente}')
print(f'Título: {titulo}')
print(f'Descrição: {descricao}')
print(f'Prioridade: {prioridade}')
print(f'Status: {status}')