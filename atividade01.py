# gerador_senha.py
import secrets
import string

def gerar_senha(tamanho=12, usar_maiusculas=True, usar_minusculas=True,
                usar_numeros=True, usar_simbolos=True):
    caracteres = ""
    if usar_maiusculas:
        caracteres += string.ascii_uppercase
    if usar_minusculas:
        caracteres += string.ascii_lowercase
    if usar_numeros:
        caracteres += string.digits
    if usar_simbolos:
        caracteres += "!@#$%&*()-_=+[]{};:,.<>?/"

    if not caracteres:
        raise ValueError("Nenhum tipo de caractere selecionado para gerar a senha.")

    # Garante pelo menos um caractere de cada grupo selecionado
    senha = []
    grupos = []
    if usar_maiusculas:
        grupos.append(string.ascii_uppercase)
    if usar_minusculas:
        grupos.append(string.ascii_lowercase)
    if usar_numeros:
        grupos.append(string.digits)
    if usar_simbolos:
        grupos.append("!@#$%&*()-_=+[]{};:,.<>?/")

    # Coloca ao menos um de cada grupo (se tamanho permitir)
    for grupo in grupos:
        if len(senha) < tamanho:
            senha.append(secrets.choice(grupo))

    # Preenche o restante
    while len(senha) < tamanho:
        senha.append(secrets.choice(caracteres))

    # Embaralha a senha final de forma segura
    secrets.SystemRandom().shuffle(senha)
    return ''.join(senha)


if __name__ == "__main__":
    try:
        tamanho = int(input("Tamanho da senha (ex: 12): "))
        if tamanho < 4:
            print("Recomendado tamanho mínimo: 4")
        senha = gerar_senha(tamanho=tamanho)
        print("\nSenha gerada:", senha)
    except ValueError:
        print("Entrada inválida. Informe um número inteiro para o tamanho.")
