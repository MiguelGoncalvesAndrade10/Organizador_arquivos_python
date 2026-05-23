import os
import shutil
import time
from send2trash import send2trash  # Nossa nova ferramenta para a Lixeira

def organizar_e_limpar(pastas_alvo):
    # Dicionário APENAS para os arquivos que vamos guardar
    regras = {
        ".pdf": "Documentos_Antigos",
        ".jpg": "Imagens_Antigas",
        ".png": "Imagens_Antigas",
        ".mp4": "Videos_Antigos"
        # Removemos o .exe daqui, pois ele tem uma nova regra!
    }
    
    LIMITE_DIAS = 30
    segundos_em_30_dias = LIMITE_DIAS * 24 * 60 * 60
    tempo_atual = time.time()
    
    arquivos_movidos = 0
    instaladores_apagados = 0
    
    print("🤖 Iniciando a faxina e limpeza da lixeira...\n")

    for pasta in pastas_alvo:
        print(f"📂 Vasculhando a pasta: {pasta}")
        
        if not os.path.exists(pasta):
            print(f"⚠️ Pasta não encontrada: {pasta}\n")
            continue

        for arquivo in os.listdir(pasta):
            caminho_completo = os.path.join(pasta, arquivo)
            
            if os.path.isfile(caminho_completo):
                tempo_acesso = os.path.getatime(caminho_completo)
                diferenca_segundos = tempo_atual - tempo_acesso
                
                # Regra: Só mexe em arquivos inativos (mais de 30 dias)
                if diferenca_segundos > segundos_em_30_dias:
                    nome, extensao = os.path.splitext(arquivo)
                    extensao = extensao.lower()
                    
                    # ---------------------------------------------------------
                    # A NOVA LÓGICA DA LIXEIRA
                    # Se for um instalador velho, manda pro lixo!
                    if extensao in [".exe", ".msi"]:
                        send2trash(caminho_completo)
                        print(f"🗑️ Instalador velho pra lixeira: {arquivo}")
                        instaladores_apagados += 1
                    
                    # Se não for instalador, segue a regra normal de arquivar
                    else:
                        if extensao in regras:
                            nome_pasta_destino = regras[extensao]
                        else:
                            nome_pasta_destino = "Outros_Antigos"
                            
                        caminho_destino = os.path.join(pasta, nome_pasta_destino)
                        
                        if not os.path.exists(caminho_destino):
                            os.mkdir(caminho_destino)
                        
                        caminho_final_arquivo = os.path.join(caminho_destino, arquivo)
                        
                        if not os.path.exists(caminho_final_arquivo):
                            shutil.move(caminho_completo, caminho_destino)
                            print(f"✅ Arquivado: {arquivo} ---> {nome_pasta_destino}")
                            arquivos_movidos += 1
                    # ---------------------------------------------------------

    print(f"\n🚀 Concluído! {arquivos_movidos} arquivos guardados e {instaladores_apagados} instaladores jogados na lixeira.")

# --- Execução ---
# Altere para a sua pasta real de Downloads
minhas_pastas = [
    r"C:\Users\migue\Downloads"
]

organizar_e_limpar(minhas_pastas)