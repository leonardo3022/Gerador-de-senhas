import random
import string

def gerar_senha(comprimento=12, incluir_maiusculas=True, incluir_numeros=True, incluir_especiais=True):
    """
    Gera uma senha aleatória segura com base nos critérios escolhidos.
    """
    # OBRIGATÓRIO: A senha sempre terá pelo menos letras minúsculas
    caracteres = string.ascii_lowercase
    
    # Adiciona outros tipos de caracteres se o usuário desejar
    if incluir_maiusculas:
        caracteres += string.ascii_uppercase
    if incluir_numeros:
        caracteres += string.digits
    if incluir_especiais:
        caracteres += string.punctuation

    # Garante que o comprimento mínimo seja seguro
    if comprimento < 4:
        comprimento = 4

    # Gera a senha escolhendo caracteres aleatórios do grupo montado
    senha = "".join(random.choice(caracteres) for _ in range(comprimento))
    return senha

def exibir_menu():
    print("=" * 40)
    print(" 🔐 GERADOR DE SENHAS SEGURAS EM PYTHON 🔐")
    print("=" * 40)
    
    try:
        # Pergunta o tamanho da senha ao usuário
        tamanho = int(input("Digite o comprimento desejado para a senha (padrão 12): ") or 12)
        
        # Pergunta as preferências (pressione Enter para Sim ou qualquer tecla + Enter para Não)
        maiusculas = input("Incluir letras MAIÚSCULAS? (S/n): ").lower() != 'n'
        numeros = input("Incluir números? (S/n): ").lower() != 'n'
        especiais = input("Incluir caracteres especiais? (S/n): ").lower() != 'n'
        
        # Gera a senha chamando a função
        senha_gerada = gerar_senha(tamanho, maiusculas, numeros, especiais)
        
        # Exibe o resultado final de forma destacada
        print("\n" + "-" * 40)
        print(f"🔑 Sua senha gerada é: {senha_gerada}")
        print("-" * 40 + "\n")
        
    except ValueError:
        print("\n❌ Erro: Por favor, digite um número válido para o comprimento.")

# Garante que o script só rode se for executado diretamente
if __name__ == "__main__":
    exibir_menu()