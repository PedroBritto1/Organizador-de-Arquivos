from pathlib import Path

categorias = {
    ".png": "Imagens",
    ".jpg": "Imagens",
    ".gif": "Imagens",
    ".pdf": "Documentos",
    ".docx": "Documentos",
    ".txt": "Documentos",
    ".mp3": "Audios",
    ".jpeg": "Imagens"
}

pasta_destino = []
for nome in categorias.values():
    if nome not in pasta_destino:
        pasta_destino.append(nome)
pasta_destino.append("Outros")

def organiza_pasta(item, pasta_raiz):
    extensao = item.suffix.lower()
    nome_da_pasta = categorias.get(extensao, "Outros")
    destino = pasta_raiz / nome_da_pasta
    destino.mkdir(exist_ok=True)

    arquivo_final = destino / item.name
    contador = 1

    
    while arquivo_final.exists():
        novo_nome = f"{item.stem}_{contador}{item.suffix}"
        arquivo_final = destino / novo_nome
        contador += 1

    item.rename(arquivo_final)


while True:
    nome_pasta = input("Qual pasta deseja organizar? ").strip()
    pasta = Path(nome_pasta)

    if nome_pasta != "" and pasta.is_dir():
        destino = []
        for nome in pasta_destino:
            destino.append(pasta/nome)

        arquivos = []
        for a in pasta.rglob("*"):
            if a.is_file() and a.parent not in destino:
                arquivos.append(a)

        for item in arquivos:
            organiza_pasta(item,pasta)

        print("Organização concluída com sucesso!")
        break
    else:
        print("Digite uma pasta válida no computador!")