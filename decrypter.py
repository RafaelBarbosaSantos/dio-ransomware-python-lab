import os
import pyaes

with open("chave.key", "rb") as f:
    chave = f.read()

pasta = "arquivos_teste"
for nome in os.listdir(pasta):
    if nome.endswith(".locked"):
        caminho = os.path.join(pasta, nome)
        with open(caminho, "rb") as f:
            dados = f.read()
        aes = pyaes.AESModeOfOperationCTR(chave)
        dados_originais = aes.decrypt(dados)
        nome_original = nome.replace(".locked", "")
        with open(os.path.join(pasta, nome_original), "wb") as f:
            f.write(dados_originais)
        os.remove(caminho)
        print(f"Restaurado: {nome} -> {nome_original}")

print("Arquivos restaurados com sucesso.")
