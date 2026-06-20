def exibir_jarvis(texto: str):
    """Formata a resposta do Jarvis na tela."""
    print(f"\n🤖 JARVIS: {texto}")

def obter_entrada_usuario():
    """Formata a linha onde você digita os comandos."""
    print("\n" + "="*50)
    return input("💻 Digite sua ordem, Senhor: ")