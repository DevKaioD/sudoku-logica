#DEMONSTRACAO DE USO DO SOLVER

from pysat.solvers import Glucose4
# formula = Glucose4()
# formula.add_clause([1, 2])   # (p v q)
# formula.add_clause([-1, 2])  # (~p v q)
# formula.add_clause([1, -2])  # (p v ~q)
# formula.add_clause([-1, -2]) # (~p v ~q)
# print(formula.solve())
# print(formula.get_model())

#CRIANDO OS SIMBOLOS PROPOSICIONAIS

#ISSO REALMENTE NAO É CLEAN CODE
mapping_to_int = {}   #MAPEIA CADA SIMBOLO PARA UM INTEIRO
mapping_from_int = {} #MAPEIA DE VOLTA INT -> SIMBOLO
counter_mapping = 1

#nomenclatura das variáveis:
#quadrante: os 9 quadrados mais externos do sudoku
#matrix: posição dos 9 quadrados internos de um quadrante
#value: valor da posicao de um quadrado interno. Vai de 1 até 9

#exemplo: 7_1_2_3_2
#significa que o numero 7 está na posicao 1,2 do quadrante 3,2

for quadrant_i in [1, 2, 3]:
    for quadrant_j in [1, 2, 3]:
        for matrix_i in [1, 2, 3]:
            for matrix_j in [1, 2, 3]:
                for value in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
                    proposition = f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"
                    mapping_to_int[proposition] = counter_mapping
                    mapping_from_int[counter_mapping] = proposition
                    counter_mapping += 1

# print(mapping_to_int)

formula = []

#NAO É CLEAN CODE
#GARANTE QUE SE CADA QUADRADINHO TIVER UM NUMERO, ELE É O UNICO
for quadrant_i in [1, 2, 3]:
    for quadrant_j in [1, 2, 3]:
        for matrix_i in [1, 2, 3]:
            for matrix_j in [1, 2, 3]:
                for value in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
                    for different_value in list(range(value + 1, 10)):
                        literal_1 = mapping_to_int[f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"]
                        literal_2 = mapping_to_int[f"{different_value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"]
                        formula.append([-literal_1, -literal_2])

#GARANTIR QUE CADA QUADRADINHO TEM PELO MENOS UM NUMERO DE 1 A 9
for quadrant_i in [1, 2, 3]:
    for quadrant_j in [1, 2, 3]:
        for matrix_i in [1, 2, 3]:
            for matrix_j in [1, 2, 3]:
                clause = []
                for value in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
                    proposition = mapping_to_int[f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"]
                    clause.append(proposition)
                formula.append(clause)

# GARANTIR QUE NÃO HAJA NÚMEROS REPETIDOS DENTRO DE UM MESMO QUADRANTE
for quadrant_i in [1, 2, 3]:
    for quadrant_j in [1, 2, 3]:
        celulas_quadrante = [(mi, mj) for mi in [1, 2, 3] for mj in [1, 2, 3]]
        for value in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
            for idx1 in range(len(celulas_quadrante)):
                for idx2 in range(idx1 + 1, len(celulas_quadrante)):
                    mi1, mj1 = celulas_quadrante[idx1]
                    mi2, mj2 = celulas_quadrante[idx2]
                    literal_1 = mapping_to_int[f"{value}_{mi1}_{mj1}_{quadrant_i}_{quadrant_j}"]
                    literal_2 = mapping_to_int[f"{value}_{mi2}_{mj2}_{quadrant_i}_{quadrant_j}"]
                    formula.append([-literal_1, -literal_2])

# GARANTIR QUE NÃO HAJA NÚMEROS REPETIDOS NA MESMA LINHA GLOBAL
for quadrant_i in [1, 2, 3]:
    for matrix_i in [1, 2, 3]:
        posicoes_linha = [(qj, mj) for qj in [1, 2, 3] for mj in [1, 2, 3]]
        for value in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
            for idx1 in range(len(posicoes_linha)):
                for idx2 in range(idx1 + 1, len(posicoes_linha)):
                    qj1, mj1 = posicoes_linha[idx1]
                    qj2, mj2 = posicoes_linha[idx2]
                    literal_1 = mapping_to_int[f"{value}_{matrix_i}_{mj1}_{quadrant_i}_{qj1}"]
                    literal_2 = mapping_to_int[f"{value}_{matrix_i}_{mj2}_{quadrant_i}_{qj2}"]
                    formula.append([-literal_1, -literal_2])

# GARANTIR QUE NÃO HAJA NÚMEROS REPETIDOS NA MESMA COLUNA GLOBAL
for quadrant_j in [1, 2, 3]:
    for matrix_j in [1, 2, 3]:
        posicoes_coluna = [(qi, mi) for qi in [1, 2, 3] for mi in [1, 2, 3]]
        for value in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
            for idx1 in range(len(posicoes_coluna)):
                for idx2 in range(idx1 + 1, len(posicoes_coluna)):
                    qi1, mi1 = posicoes_coluna[idx1]
                    qi2, mi2 = posicoes_coluna[idx2]
                    literal_1 = mapping_to_int[f"{value}_{mi1}_{matrix_j}_{qi1}_{quadrant_j}"]
                    literal_2 = mapping_to_int[f"{value}_{mi2}_{matrix_j}_{qi2}_{quadrant_j}"]
                    formula.append([-literal_1, -literal_2])

print(len(formula))