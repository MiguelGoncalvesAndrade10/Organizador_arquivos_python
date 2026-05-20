import os
import shutil

# 1. Defina as pastas
pasta_downloads = r"C:\Users\migue\organizador_arquivos\pasta_teste""" # Mude para o caminho real da sua pasta

# 2. Defina as regras (Dicionário: Extensão -> Pasta Destino)
regras = {
    ".pdf": "Documentos",
    ".jpg": "Imagens",
    ".png": "Imagens",
    ".mp4": "Videos",
    ".exe": "Instaladores",
    ".txt": "Texto",
    ".pptx": "Apresentação"
}

# 3. A Lógica (O loop)
# Dica para pesquisar na IA: "Como listar todos os arquivos de uma pasta em Python usando os.listdir?"
for arquivo in os.listdir(pasta_downloads):
    # 3. A Lógica (O loop)
    # Pega o caminho completo do arquivo (ex: C:\pasta_teste\boleto.pdf)
    caminho_completo = os.path.join(pasta_downloads, arquivo)
    
    # Fazemos um if para ignorar pastas, queremos que o bot mova apenas arquivos!
    if os.path.isfile(caminho_completo):
        
        # A mágica do split: corta o nome em dois pedaços.
        # "boleto.pdf" vira -> nome="boleto" e extensao=".pdf"
        nome, extensao = os.path.splitext(arquivo)
        
        # O bot pergunta: "Essa extensão está no meu dicionário de regras?"
        if extensao in regras:
            
            # Pega o nome da pasta que definimos (ex: "Documentos")
            nome_pasta_destino = regras[extensao]
            
            # Cria o caminho completo para a nova pasta
            caminho_destino = os.path.join(pasta_downloads, nome_pasta_destino)
            
            # Se a pasta "Documentos" ainda não existir, o bot cria ela na hora!
            if not os.path.exists(caminho_destino):
                os.mkdir(caminho_destino)
            
            # Ação final: Move o arquivo do caminho antigo para a pasta nova
            shutil.move(caminho_completo, caminho_destino)
            
            # Um printzinho só pra gente ver no terminal o que ele fez
            print(f"Arquivo movido: {arquivo} ---> {nome_pasta_destino}")
    # Dica: "Como separar o nome do arquivo da extensão usando os.path.splitext?"
    
    print("projeto finalizado!")
    # Dica: "Se a extensão estiver nas minhas regras, como eu crio a pasta destino (se ela não existir) e movo o arquivo usando shutil.move?"