
import random
from tsp import cidades_base, calcular_fitness
from metodos_selecao import selecionar_por_torneio
from operadores_ag import crossover_ordenado, mutacao_por_troca

class IndividuoTSP:

    def __init__(self, genes_rota):
        self.genes = genes_rota
        self.fitness = calcular_fitness(self.genes)

class AG: 
    def __init__(self, tamanho_pop):
        self.tamanho_pop = tamanho_pop
        self.populacao = []
        
        
        for _ in range(tamanho_pop):
            genes_novos = random.sample(cidades_base, len(cidades_base))
            self.populacao.append(IndividuoTSP(genes_novos))

    def obter_melhor(self):
        return max(self.populacao, key=lambda ind: ind.fitness)

    def executar_geracao(self, p_cross, p_mut, p_torneio, n_elite):
        nova_populacao = []
        
        
        if n_elite > 0:
            pop_ordenada = sorted(self.populacao, key=lambda ind: ind.fitness, reverse=True)
            nova_populacao.extend(pop_ordenada[:n_elite])
            
      
        while len(nova_populacao) < self.tamanho_pop:
            
            
            pai1 = selecionar_por_torneio(self.populacao, p_torneio)
            pai2 = selecionar_por_torneio(self.populacao, p_torneio)
            
          
            gene_filho = pai1.genes 
            if random.random() < p_cross:
                gene_filho = crossover_ordenado(pai1.genes, pai2.genes)
            
          
            gene_filho = mutacao_por_troca(gene_filho, p_mut)
            
           
            nova_populacao.append(IndividuoTSP(gene_filho))
            
      
        self.populacao = nova_populacao

    def calcular_diversidade(self):
        genes_unicos = set(tuple(ind.genes) for ind in self.populacao)
        return len(genes_unicos)