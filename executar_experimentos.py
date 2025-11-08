import time
import numpy as np
import matplotlib.pyplot as plt
from ag import AG 


def executar_30_vezes(params_config, n_execucoes, n_geracoes):
   
    lista_resultados_finais = []
    lista_historicos_fitness = [] 
    lista_historicos_diversidade = [] 

    for i in range(1, n_execucoes + 1):
        if i % 10 == 0:
            print(f" instância {i}/{n_execucoes}")

        ag = AG(tamanho_pop=params_config['pop_size']) 

        melhor_da_execucao = ag.obter_melhor()
        historico_fitness_execucao = []
        historico_diversidade_execucao = []

        for gen in range(n_geracoes):

            historico_fitness_execucao.append(ag.obter_melhor().fitness)
            historico_diversidade_execucao.append(ag.calcular_diversidade())

            ag.executar_geracao(
                p_cross=params_config['taxa_cross'],
                p_mut=params_config['taxa_mut'],
                p_torneio=params_config['tam_torneio'],
                n_elite=params_config['num_elite']
            )

            melhor_da_geracao = ag.obter_melhor()
            if melhor_da_geracao.fitness > melhor_da_execucao.fitness:
                melhor_da_execucao = melhor_da_geracao

            historico_fitness_execucao.append(melhor_da_execucao.fitness)
    

        lista_resultados_finais.append(melhor_da_execucao.fitness)
        lista_historicos_fitness.append(historico_fitness_execucao)
        lista_historicos_diversidade.append(historico_diversidade_execucao)

    return lista_resultados_finais, lista_historicos_fitness, lista_historicos_diversidade


def gerar_graficos(nome_exp, lista_valores, resultados_finais_exp, historicos_fitness_exp, historicos_diversidade_exp):
   
    n_execucoes = len(next(iter(resultados_finais_exp.values()))) 
   
    # Gráfico Convergência Média (Distância)
    plt.figure(figsize=(10, 6))
    for valor, lista_historicos in historicos_fitness_exp.items():
        matriz = np.array(lista_historicos)
        media_fitness = np.mean(matriz, axis=0)
        media_distancia = np.divide(1.0, media_fitness, out=np.full_like(media_fitness, np.inf), where=media_fitness!=0)
        plt.plot(media_distancia, label=f'{nome_exp} = {valor}')

    plt.title(f'Convergência Média ({n_execucoes} execuções) - {nome_exp}')
    plt.xlabel('Geração')
    plt.ylabel('Melhor Distância (Média)')
    plt.legend()
    plt.grid(True)
    plt.savefig(f'convergencia_{nome_exp}.png')
    plt.close()

    # Gráfico Resultados Finais (Boxplot Distância)
    plt.figure(figsize=(10, 6))

    dados_distancia = []
    for valor in lista_valores:
        distancias = [1.0 / fit if fit != 0 else np.inf for fit in resultados_finais_exp[valor]]
        dados_distancia.append(distancias)

    labels = [ str(v) for v in lista_valores ]

    plt.boxplot(dados_distancia, labels=labels, patch_artist=True)
    plt.title(f'Resultados Finais ({n_execucoes} execuções) - {nome_exp}')
    plt.xlabel(nome_exp)
    plt.ylabel('Distância Final (Menor é melhor)')
    plt.grid(True, axis='y', linestyle='--', alpha=0.7)
    plt.savefig(f'boxplot_{nome_exp}.png')
    plt.close()

    # Gráfico Diversidade da População 
    if nome_exp == 'tam_torneio':
        plt.figure(figsize=(10, 6))
        for valor, lista_historicos_div in historicos_diversidade_exp.items():
            matriz_div = np.array(lista_historicos_div)
            media_diversidade = np.mean(matriz_div, axis=0)
            plt.plot(media_diversidade, label=f'tam_torneio = {valor}')

        plt.title(f'Diversidade Média da População ({n_execucoes} execuções)')
        plt.xlabel('Geração')
        plt.ylabel('Nº de Indivíduos Únicos (Média)')
        plt.legend()
        plt.grid(True)
        plt.savefig(f'diversidade_{nome_exp}.png')
        plt.close()


def fazer_experimento(nome_parametro, lista_valores, params_fixos, n_execucoes=30, n_geracoes=400):
    
    print("="*60)
    print(f" experimento: {nome_parametro} ---")
    print(f"Valores: {lista_valores}")
    print(f"Fixos: {params_fixos}")
    print(f"Execuções: {n_execucoes} | Gerações: {n_geracoes}")
    print("="*60)

    resultados_finais_exp = {}
    historicos_fitness_exp = {}
    historicos_diversidade_exp = {}
    tempos_execucao_exp = {} 

    tempo_inicio_exp = time.time()

    for valor in lista_valores:
        params_rodada = params_fixos.copy()
        params_rodada[nome_parametro] = valor
        print(f"\nTestando: {nome_parametro} = {valor} ({n_execucoes} execuções)")

        tempo_inicio_valor = time.time() 
        
        
        resultados, historicos_fit, historicos_div = executar_30_vezes(
            params_config=params_rodada,
            n_execucoes=n_execucoes,
            n_geracoes=n_geracoes
        )
        
       
        tempos_execucao_exp[valor] = time.time() - tempo_inicio_valor 

        
        resultados_finais_exp[valor] = resultados
        historicos_fitness_exp[valor] = historicos_fit
        historicos_diversidade_exp[valor] = historicos_div

    print(f"\n Tempo Total do Experimento {nome_parametro}: {time.time() - tempo_inicio_exp:.2f}s ---")

    
    print("Tempos de Execução por Valor (s):")
    for valor, tempo in tempos_execucao_exp.items():
        print(f"    {nome_parametro} = {valor}: {tempo:.2f}s")
    
    
    gerar_graficos(
        nome_parametro, 
        lista_valores, 
        resultados_finais_exp, 
        historicos_fitness_exp, 
        historicos_diversidade_exp 
    )



if __name__ == "__main__":

    
    PARAM_BASE = {
        'pop_size': 50,
        'taxa_mut': 0.05,
        'tam_torneio': 3,
        'num_elite': 5,
        'taxa_cross': 0.9
    }

    N_EXECUCOES = 30
    MAX_GERACOES = 400 

  
    lista_experimentos = [
        {"nome": "pop_size",    "valores": [20, 50, 100]},
        {"nome": "taxa_mut",    "valores": [0.01, 0.05, 0.10, 0.20]},
        {"nome": "tam_torneio", "valores": [2, 3, 5, 7]},
        {"nome": "num_elite",   "valores": [0, 1, 3, 5]} 
    ]

    tempo_inicio_total = time.time()

    for experimento in lista_experimentos:
        nome_parametro = experimento["nome"]
        lista_valores = experimento["valores"]

        
        params_fixos = PARAM_BASE.copy()
        if nome_parametro in params_fixos:
             del params_fixos[nome_parametro] 

        
        fazer_experimento( 
            nome_parametro=nome_parametro,
            lista_valores=lista_valores,
            params_fixos=params_fixos,
            n_execucoes=N_EXECUCOES,
            n_geracoes=MAX_GERACOES
        )
    
    print(f"\n tempo dos experimentos: {time.time() - tempo_inicio_total:.2f}s ")