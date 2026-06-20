import os
import subprocess
import pyautogui
import time
import webbrowser # Permite abrir links da internet

# Lista de comandos/programas permitidos por segurança
PROGRAMAS_PERMITIDOS = {
    "notepad": "notepad.exe",
    "chrome": "chrome.exe",
    "calc": "calc.exe",
    "steam": "steam.exe"
}

def abrir_site(url: str):
    """Abre qualquer site da internet no navegador padrão do computador."""
    # Garante que o link comece corretamente para o navegador não bugar
    if not url.startswith("http://") and not url.startswith("https://"):
        # Se o usuário disser apenas "youtube.com", nós corrigimos para "https://youtube.com"
        url = "https://" + url
        
    webbrowser.open(url)
    return f"Acessando o site solicitado no navegador, Senhor. Destino: {url}"

def criar_pasta(nome_pasta: str):
    """Cria uma pasta no diretório atual se ela não for perigosa."""
    nome_limpo = os.path.basename(nome_pasta)
    if not os.path.exists(nome_limpo):
        os.makedirs(nome_limpo)
        return f"Pasta '{nome_limpo}' criada com sucesso, senhor."
    return f"A pasta '{nome_limpo}' já existe."

def criar_arquivo(nome_arquivo: str, conteudo: str = ""):
    """Cria um arquivo de texto com conteúdo."""
    nome_limpo = os.path.basename(nome_arquivo)
    with open(nome_limpo, "w", encoding="utf-8") as f:
        f.write(conteudo)
    return f"Arquivo '{nome_limpo}' criado e escrito com sucesso."

def abrir_programa(nome_programa: str):
    """Abre apenas programas autorizados."""
    nome_min = nome_programa.lower()
    if nome_min in PROGRAMAS_PERMITIDOS:
        subprocess.Popen(PROGRAMAS_PERMITIDOS[nome_min])
        return f"Abrindo {nome_programa}, senhor."
    return f"Ação bloqueada: O programa '{nome_programa}' não está na lista de segurança."

def automacao_teclado_mouse(texto_para_digitar: str, pressionar_enter: bool = False):
    """Controla o teclado de forma segura, dando tempo para o usuário cancelar."""
    time.sleep(1) 
    pyautogui.write(texto_para_digitar, interval=0.05)
    if pressionar_enter:
        pyautogui.press('enter')
    return "Texto digitado no aplicativo em foco."