# Sudoku com Lógica

Aluno: Kaio Davidson Santos Sampaio - 554698

Programa em Python que resolve tabuleiros de Sudoku utilizando SAT Solver (Glucose4). As regras do jogo são representadas como fórmulas proposicionais e resolvidas pelo pacote `python-sat`.

## Como executar

Requisitos:

- Python 3
- `python-sat`

```bash
python -m pip install python-sat

# Interface gráfica
python interface.py

# Versão no terminal
python sudoku.py
```

O arquivo contém um tabuleiro de exemplo. Zeros representam posições vazias.

## Uso no código

```python
from sudoku import resolver_sudoku

tabuleiro = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    # restante das linhas...
]

solucao = resolver_sudoku(tabuleiro)
```

Retorna uma matriz 9x9 com a solução ou `None` quando o tabuleiro não possui solução.

## Apresentação

[Vídeo de apresentação](https://www.youtube.com/watch?v=OIZjpPX0iYY)
