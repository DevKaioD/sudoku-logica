#DEMONSTRACAO DE USO DO SOLVER
from pysat.solvers import Glucose4
formula = Glucose4()
formula.add_clause([1, 2])   # (p v q)
formula.add_clause([-1, 2])  # (~p v q)
formula.add_clause([1, -2])  # (p v ~q)
formula.add_clause([-1, -2]) # (~p v ~q)
print(formula.solve())
print(formula.get_model())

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

print(mapping_to_int)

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

print(formula)