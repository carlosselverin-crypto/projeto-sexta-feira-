from google import genai
from google.genai import types
import tools

# Sua chave de acesso oficial configurada
client = genai.Client(api_key="AQ.Ab8RN6Kr5blfX7ymbBvxcbTGx0NozG2NZa4WqbeRQUHQM2bKUQ")
MODELO = "gemini-2.5-flash"

# ADICIONADO: tools.abrir_site incluído na lista abaixo
lista_de_ferramentas = [
    tools.criar_pasta,
    tools.criar_arquivo,
    tools.abrir_programa,
    tools.abrir_site,
    tools.automacao_teclado_mouse
]

PROMPT_SISTEMA = (
    "Você é o JARVIS, um agente inteligente de automação de PC. "
    "Seu tom é britânico, formal e prestativo (use sempre 'Senhor'). "
    "Analise o pedido do usuário e use as ferramentas disponíveis para executar a ação. "
    "Se o usuário pedir para entrar em um site, rede social ou link, use a ferramenta abrir_site."
)

def processar_comando(comando_usuario: str):
    config = types.GenerateContentConfig(
        system_instruction=PROMPT_SISTEMA,
        tools=lista_de_ferramentas,
        temperature=0.2
    )
    
    response = client.models.generate_content(
        model=MODELO,
        contents=comando_usuario,
        config=config
    )
    
    return response