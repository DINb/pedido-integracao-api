def log(mensagem):
    with open("log.txt", "a") as arquivo:
        arquivo.write(mensagem + "\n")