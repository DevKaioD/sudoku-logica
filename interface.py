import tkinter as tk
from tkinter import messagebox
from sudoku import resolver_sudoku, sudoku_atividade

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Resolvedor de Sudoku - Lógica para Computação (SAT)")
        self.root.resizable(False, False)
        self.celulas = [[None for _ in range(9)] for _ in range(9)]
        self.criar_grade()
        self.criar_botoes()
        self.carregar_tabuleiro(sudoku_atividade, eh_inicial=True)

    def criar_grade(self):
        frame_principal = tk.Frame(self.root, bg="#1e1e1e", padx=4, pady=4)
        frame_principal.pack(padx=15, pady=15)

        for qi in range(3):
            for qj in range(3):
                quadrante = tk.Frame(frame_principal, bg="#1e1e1e", bd=1, relief="solid")
                quadrante.grid(row=qi, column=qj, padx=2, pady=2)

                for mi in range(3):
                    for mj in range(3):
                        linha = qi * 3 + mi
                        coluna = qj * 3 + mj
                        entrada = tk.Entry(
                            quadrante, width=2, font=("Arial", 20, "bold"),
                            justify="center", bd=1, relief="solid"
                        )
                        entrada.grid(row=mi, column=mj, padx=1, pady=1, ipady=4)
                        self.celulas[linha][coluna] = entrada

    def criar_botoes(self):
        frame_botoes = tk.Frame(self.root)
        frame_botoes.pack(pady=(0, 15))

        tk.Button(
            frame_botoes, text="Resolver com SAT", font=("Arial", 11, "bold"),
            bg="#1565c0", fg="white", padx=12, pady=5, command=self.resolver
        ).pack(side="left", padx=5)

        tk.Button(
            frame_botoes, text="Carregar Exemplo", font=("Arial", 11),
            padx=10, pady=5, command=lambda: self.carregar_tabuleiro(sudoku_atividade, True)
        ).pack(side="left", padx=5)

        tk.Button(
            frame_botoes, text="Limpar Grade", font=("Arial", 11),
            padx=10, pady=5, command=self.limpar
        ).pack(side="left", padx=5)

    def carregar_tabuleiro(self, tabuleiro, eh_inicial=False):
        for i in range(9):
            for j in range(9):
                val = tabuleiro[i][j]
                celula = self.celulas[i][j]
                celula.delete(0, tk.END)
                if val != 0:
                    celula.insert(0, str(val))
                    if eh_inicial:
                        celula.config(fg="#111111", bg="#e8eaf6")

    def ler_tabuleiro(self):
        tabuleiro = [[0 for _ in range(9)] for _ in range(9)]
        for i in range(9):
            for j in range(9):
                texto = self.celulas[i][j].get().strip()
                if texto:
                    if not texto.isdigit() or not (1 <= int(texto) <= 9):
                        raise ValueError(f"Valor inválido na linha {i+1}, coluna {j+1}.")
                    tabuleiro[i][j] = int(texto)
        return tabuleiro

    def resolver(self):
        try:
            entrada = self.ler_tabuleiro()
        except ValueError as e:
            messagebox.showerror("Entrada Inválida", str(e))
            return

        solucao = resolver_sudoku(entrada)
        if solucao:
            for i in range(9):
                for j in range(9):
                    if entrada[i][j] == 0:
                        self.celulas[i][j].delete(0, tk.END)
                        self.celulas[i][j].insert(0, str(solucao[i][j]))
                        self.celulas[i][j].config(fg="#1565c0", bg="#ffffff")
        else:
            messagebox.showwarning("Insatisfazível", "Este Sudoku não possui solução!")

    def limpar(self):
        for i in range(9):
            for j in range(9):
                self.celulas[i][j].delete(0, tk.END)
                self.celulas[i][j].config(fg="#111111", bg="#ffffff")

if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()