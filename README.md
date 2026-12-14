# Ransomware com Python — Laboratório DIO

Projeto da Formação Cybersecurity Specialist (DIO): simulação educacional
de ransomware em ambiente isolado, apenas com arquivos de teste.

## Como funciona
- `encrypter.py` criptografa os arquivos da pasta `arquivos_teste`
  usando AES-256 (biblioteca pyaes) e salva a chave em `chave.key`.
- `decrypter.py` usa a chave salva para restaurar os arquivos originais.

## Como executar
1. `pip3 install pyaes`
2. `python3 encrypter.py`
3. `python3 decrypter.py`

## Evidências
Prints da criptografia e da restauração dos arquivos neste respositório.

## O que aprendi
Ransomware real usa criptografia forte e apaga os originais para exigir
resgate. A defesa é backup offline/testado, antivírus/EDR atualizado,
menor privilégio e nunca pagar o resgate.

> Uso exclusivamente educacional, em laboratório isolado.
