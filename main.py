def calcular_ataques(tabuleiro):
    ataques = 0
    num = len(tabuleiro)
    for i in range(num):
        for j in range(i + 1, num):
            if tabuleiro[i] == tabuleiro[j] or abs(i - j) == abs(tabuleiro[i] - tabuleiro[j]):
                ataques += 1

    return ataques
teste_linha = [0, 0, 0, 0, 0, 0, 0, 0]

#  ======== TESTES =======
print(f"Ataques na mesma linha: {calcular_ataques(teste_linha)} (Esperado: 28)")


teste_solucao = [0, 4, 7, 5, 2, 6, 1, 3]
print(f"Ataques em solução válida: {calcular_ataques(teste_solucao)} (Esperado: 0)")

teste_simples = [0, 0, 2, 3, 4, 5, 6, 7]
print(f"Ataques em tabuleiro simples: {calcular_ataques(teste_simples)} (Esperado: 1)")