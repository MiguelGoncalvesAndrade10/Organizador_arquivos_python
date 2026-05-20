import os
import shutil

# 1. Colocamos tudo dentro de uma "caixa" chamada função
def organizar_arquivos(pasta_alvo):
    
    regras = {
        ".pdf": "Documentos",
        ".jpg": "Imagens",
        ".png": "Imagens",
        ".mp4": "Videos",
        ".exe": "Instaladores"
    }
    
    arquivos_movidos = 0 # Um contador para o nosso relatório final
    
    print("🤖 Iniciando a faxina...\n")

    for arquivo in os.listdir(pasta_alvo):
        caminho_completo = os.path.join(pasta_alvo, arquivo)
        
        if os.path.isfile(caminho_completo):
            nome, extensao = os.path.splitext(arquivo)
            
            # Melhoria: Força a extensão a ficar minúscula (ex: .JPG vira .jpg)
            extensao = extensao.lower()
            
            # Melhoria: Se conhecer a regra, usa ela. Se não, manda pra "Outros"
            if extensao in regras:
                nome_pasta_destino = regras[extensao]
            else:
                nome_pasta_destino = "Outros"
                
            caminho_destino = os.path.join(pasta_alvo, nome_pasta_destino)
            
            if not os.path.exists(caminho_destino):
                os.mkdir(caminho_destino)
            
            # Melhoria: Checa se o arquivo já existe lá dentro antes de mover
            caminho_final_arquivo = os.path.join(caminho_destino, arquivo)
            
            if not os.path.exists(caminho_final_arquivo):
                shutil.move(caminho_completo, caminho_destino)
                print(f"✅ Movido: {arquivo} ---> {nome_pasta_destino}")
                arquivos_movidos += 1
            else:
                print(f"⚠️ Ignorado (Já existe): {arquivo}")

    # Relatório final
    print(f"\n🚀 Faxina concluída! {arquivos_movidos} arquivos foram organizados.")

# --- Área de Execução ---
# É aqui que você chama o seu robô para trabalhar
minha_pasta = r"C:\Caminho\Para\Sua\pasta_teste"
organizar_arquivos(minha_pasta)