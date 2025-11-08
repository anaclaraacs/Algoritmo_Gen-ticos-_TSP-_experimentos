
import random

def crossover_ordenado(gene_pai1, gene_pai2):

    tamanho = len(gene_pai1) # 13
    
    gene_filho = [-1] * tamanho
    
    p1 = random.randint(0, tamanho - 2)
    p2 = random.randint(p1 + 1, tamanho - 1)
    
    gene_filho[p1:p2+1] = gene_pai1[p1:p2+1]
    
    cidades_a_inserir = []
    for cidade in gene_pai2:
        if cidade not in gene_filho:
            cidades_a_inserir.append(cidade)
            
    idx_inserir = 0
    for i in range(tamanho):
        if gene_filho[i] == -1:
            gene_filho[i] = cidades_a_inserir[idx_inserir]
            idx_inserir += 1
            
    return gene_filho

def mutacao_por_troca(gene_rota, taxa_mutacao):
    if random.random() < taxa_mutacao:
        tamanho = len(gene_rota) # 13
        
        idx1 = random.randint(0, tamanho - 1)
        idx2 = random.randint(0, tamanho - 1)
        
        while idx1 == idx2:
            idx2 = random.randint(0, tamanho - 1)
            
        cidade_temp = gene_rota[idx1]
        gene_rota[idx1] = gene_rota[idx2]
        gene_rota[idx2] = cidade_temp
        
    return gene_rota