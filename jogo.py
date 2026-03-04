import random

palavras = ["python", "computador", "programacao", "desenvolvimento", "teclado", "monitor", "internet", "algoritmo", "variavel", "funcao",
"estrutura", "condicao", "repeticao", "objeto", "classe", "metodo", "sistema", "arquivo", "memoria", "processador",
"navegador", "servidor", "aplicativo", "tecnologia", "digital", "eletronico", "robotica", "inteligencia", "artificial", "dados",
"banco", "rede", "seguranca", "criptografia", "interface", "usuario", "plataforma", "software", "hardware", "codigo",
"debug", "compilador", "framework", "biblioteca", "variacao", "modelo", "simulacao", "projeto", "startup", "inovacao",
"criatividade", "design", "grafico", "animacao", "video", "imagem", "audio", "musica", "filme", "serie",
"livro", "historia", "aventura", "fantasia", "misterio", "romance", "poesia", "ciencia", "quimica", "fisica",
"biologia", "matematica", "geografia", "historiador", "filosofia", "psicologia", "educacao", "universidade", "escola", "professor",
"estudante", "trabalho", "empresa", "negocio", "economia", "financa", "mercado", "produto", "servico", "cliente",
"viagem", "turismo", "praia", "montanha", "cidade", "campo", "floresta", "deserto", "oceano", "planeta"]

palavras_acertadas = []
palavra_secreta = random.choice(palavras)
tentativas = 6

while tentativas > 0:
    letra = input("Digite uma letra: ").lower()

    if letra in palavra_secreta:
        palavras_acertadas.append(letra)
        print("Acertou!")
    else:
        tentativas -= 1
        print("Errou! Tentativas restantes:", tentativas)

    palavra_mostrada = ""
    for letra_secreta in palavra_secreta:
        if letra_secreta in palavras_acertadas:
            palavra_mostrada += letra_secreta + " "
        else:
            palavra_mostrada += "_ "

    print(palavra_mostrada.strip())

    if "_" not in palavra_mostrada:
        print("Parabéns! Você acertou a palavra secreta:", palavra_secreta)
        break

if tentativas == 0:
    print("Você perdeu! A palavra secreta era:", palavra_secreta)