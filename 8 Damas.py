import random
def calcular_ataques(tabuleiro):
    ataques = 0
    num = len(tabuleiro)
    for i in range(num):
        for j in range(i + 1, num):
            if tabuleiro[i] == tabuleiro[j] or abs(i - j) == abs(tabuleiro[i] - tabuleiro[j]):
                ataques += 1

    return ataques

def gerar_tabuleiro():
    return [random.randint(0,7) for x in range(8)]


def executar_algoritmo(populacao_tamanho=100, geracoes=1000):
    populacao = [gerar_tabuleiro() for x in range(populacao_tamanho)]

    for gen in range(geracoes):
        populacao.sort(key=calcular_ataques)
        if calcular_ataques(populacao[0]) == 0:
            return populacao[0], gen

        nova_populacao = populacao[:20]

        while len(nova_populacao) < populacao_tamanho:
            pai1, pai2 = random.sample(nova_populacao[:50], 2)
            filho = pai1[:4] + pai2[4:]

            if random.random() < 0.3:
                filho[random.randint(0,7)] = random.randint(0,7)

            nova_populacao.append(filho)
        populacao = nova_populacao
    return nova_populacao[0], geracoes

def imprimir_tabuleiro(solucao):
    print("\nTabuleiro Final:")
    for linha in range(8):
        linha_str = ""
        for coluna in range(8):
            if solucao[coluna] == linha:
                linha_str += " Q "
            else:
                linha_str += " . "
        print(linha_str)

imprimir_tabuleiro([1, 4, 6, 0, 2, 7, 5, 3])


solucao, geracao = executar_algoritmo()
print(f"Solução encontrada na geração {geracao}: {solucao}")
print(f"Total de ataques: {calcular_ataques(solucao)}")