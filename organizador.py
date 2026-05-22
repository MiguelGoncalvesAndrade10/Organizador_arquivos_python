import os
import shutil
import time

def organizar_arquivos_inativos(pastas_alvo):
    # Dicionário com nomes de pastas para arquivos antigos
    regras = {
        ".pdf": "Documentos_Antigos",
        ".jpg": "Imagens_Antigas",
        ".png": "Imagens_Antigas",
        ".mp4": "Videos_Antigos",
        ".exe": "Instaladores_Antigos"
    }
    
    # 1. Configurando o Tempo
    LIMITE_DIAS = 30
    # Calcula 30 dias em segundos (30 dias * 24 horas * 60 min * 60 seg)
    segundos_em_30_dias = LIMITE_DIAS * 24 * 60 * 60
    tempo_atual = time.time() # Pega o exato momento de agora
    
    arquivos_movidos = 0
    print("🤖 Iniciando a faxina de arquivos inativos...\n")

    # 2. O Loop Duplo: Passa por cada pasta da sua lista
    for pasta in pastas_alvo:
        print(f"📂 Vasculhando a pasta: {pasta}")
        
        # Checa se o caminho da pasta está certo para não dar erro
        if not os.path.exists(pasta):
            print(f"⚠️ Pasta não encontrada: {pasta}\n")
            continue

        # 3. Varre os arquivos da pasta atual
        for arquivo in os.listdir(pasta):
            caminho_completo = os.path.join(pasta, arquivo)
            
            if os.path.isfile(caminho_completo):
                
                # Pega a data do último acesso ao arquivo
                tempo_acesso = os.path.getatime(caminho_completo)
                
                # Faz a continha da diferença de tempo
                diferenca_segundos = tempo_atual - tempo_acesso
                
                # 4. A Regra de Ouro: Só mexe se for maior que 30 dias
                if diferenca_segundos > segundos_em_30_dias:
                    nome, extensao = os.path.splitext(arquivo)
                    extensao = extensao.lower()
                    
                    if extensao in regras:
                        nome_pasta_destino = regras[extensao]
                    else:
                        nome_pasta_destino = "Outros_Antigos"
                        
                    # Cria a pastinha de velharias DENTRO da pasta original
                    caminho_destino = os.path.join(pasta, nome_pasta_destino)
                    
                    if not os.path.exists(caminho_destino):
                        os.mkdir(caminho_destino)
                    
                    caminho_final_arquivo = os.path.join(caminho_destino, arquivo)
                    
                    if not os.path.exists(caminho_final_arquivo):
                        shutil.move(caminho_completo, caminho_destino)
                        dias_sem_uso = int(diferenca_segundos / 86400) # Só pra exibir bonito no terminal
                        print(f"✅ {dias_sem_uso} dias sem uso! Movido: {arquivo} ---> {nome_pasta_destino}")
                        arquivos_movidos += 1

    # Relatório final
    print(f"\n🚀 Faxina concluída! {arquivos_movidos} arquivos esquecidos foram arquivados.")

# --- Área de Execução ---
# Usamos uma "lista" (colchetes) para o robô limpar várias pastas de uma vez.
# Mude esses caminhos para os nomes reais do seu usuário no Windows!
minhas_pastas = [
    r"C:\Users\migue\Downloads",
    r"C:\Users\migue\Documents"
]

organizar_arquivos_inativos(minhas_pastas)