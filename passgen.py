
import random
import string

try:
    import pyperclip
except ImportError:
    pyperclip = None
    print("⚠ Módulo 'pyperclip' não encontrado. Para copiar para o clipboard, instale com: pip install pyperclip")

def gerar_senha(tamanho=12, letras=True, numeros=True, simbolos=True):
    """Gera uma senha com base nas opções fornecidas."""
    caracteres = ""

    if letras:
        caracteres += string.ascii_letters  # Letras maiúsculas + minúsculas
    if numeros:
        caracteres += string.digits  # Números
    if simbolos:
        caracteres += string.punctuation  # Símbolos especiais

    if not caracteres:
        raise ValueError("Nenhum tipo de caractere selecionado!")

    senha = "".join(random.choice(caracteres) for _ in range(tamanho))
    return senha

def main():
    print("🔐 Gerador de Senhas Seguras 🔐\n")

    tamanho = int(input("Digite o tamanho da senha, sendo o tamanho em número: "))
    letras = input("Incluir letras? (s/n): ").strip().lower() == "s"
    numeros = input("Incluir números? (s/n): ").strip().lower() == "s"
    simbolos = input("Incluir símbolos? (s/n): ").strip().lower() == "s"7

    try:
        senha = gerar_senha(tamanho, letras, numeros, simbolos)
    except ValueError as e:
        print(f"Erro: {e}")
        return

    print(f"\n Sua senha gerada: {senha}")

    if pyperclip:
        pyperclip.copy(senha)
        print("📋 Senha copiada para a área de transferência!")
    else:
        print("⚠ Não foi possível copiar para o clipboard (pyperclip não instalado).")

if __name__ == "__main__":
    main()