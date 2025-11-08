
import random

def selecionar_por_torneio(populacao_atual, tamanho_torneio): 
    competidores = random.sample(populacao_atual, tamanho_torneio)
    vencedor = competidores[0]
    for i in range(1, len(competidores)):
        if competidores[i].fitness > vencedor.fitness:
            vencedor = competidores[i]
            
    return vencedor