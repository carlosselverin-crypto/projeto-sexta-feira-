from datetime import datetime

LOG_FILE = "jarvis_execution.log"

def registrar_log(comando: str, acao_executada: str, status: str):
    """Grava tudo em um arquivo de texto para você fiscalizar o que o Jarvis fez."""
    data_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"[{data_hora}] [{status.upper()}] Comando: {comando} -> Ação: {acao_executada}\n"
    
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_line)