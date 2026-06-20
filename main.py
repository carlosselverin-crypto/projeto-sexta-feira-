import asyncio
import chat
import brain
import memory
import tools

async def main():
    chat.exibir_jarvis("Sistemas de Agente de Automação iniciados. Às suas ordens, senhor.")
    
    while True:
        try:
            comando = chat.obter_entrada_usuario()
            if not comando:
                continue
                
            comando_low = comando.lower().strip()
            if comando_low in ["desligar", "sair", "encerrar"]:
                chat.exibir_jarvis("Desativando matriz de inteligência. Até logo, senhor.")
                break
                
            resposta_brain = brain.processar_comando(comando)
            
            if resposta_brain.function_calls:
                for call in resposta_brain.function_calls:
                    nome_funcao = call.name
                    argumentos = call.args
                    
                    chat.exibir_jarvis(f"Executando ação solicitada: {nome_funcao}...")
                    
                    func = getattr(tools, nome_funcao)
                    resultado = func(**argumentos)
                    
                    chat.exibir_jarvis(resultado)
                    memory.registrar_log(comando, f"{nome_funcao}({argumentos})", "Sucesso")
            else:
                chat.exibir_jarvis(resposta_brain.text)
                memory.registrar_log(comando, "Conversa de texto", "Info")
                
            # TRAVA DE SEGURANÇA: Espera 2 segundos antes de liberar o próximo comando
            await asyncio.sleep(2)
                
        except SystemExit:
            break
        except Exception as e:
            chat.exibir_jarvis("Houve uma falha na execução da diretriz, senhor. Aguardando estabilização...")
            print(f"[ERRO AGENTE]: {e}")
            memory.registrar_log(comando, str(e), "Erro")
            # Se der erro, espera 5 segundos para não estourar a cota da API
            await asyncio.sleep(5)

if __name__ == "__main__":
    asyncio.run(main())