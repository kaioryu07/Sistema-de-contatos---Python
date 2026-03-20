import tkinter as tk
def clicar(botao):
    if botao == '=':
        try:
            resultado = str(eval(entrada.get()))
            entrada.delete(0, tk.END)
            entrada.insert(tk.END, 
resultado)
        except:
            entrada.delete(0, tk,END)
            entrada.insert(tk.END, '1')
    elif botao == 'C':
        entrada.delete(0, tk.END)
    else:
        entrada.insert(tk.END, botao)
janela = tk.Tk()
janela.title('calculadora')
janela.resizable(False, False)
entrada = tk.Entry(janela, width=20,
font=('Arial', 20), borderwidth=5, 
justify='right')
entrada.grid(row=0, column=0, 
columnspan=4, padx=10, pady=10)
botoes = [
      '7', '8', '9', '/',
      '4', '5', '6', '*',
      '1', '2', '3', '-',
      'C', '0', '=', '+'
]
linha = 1
coluna = 0
for botao in botoes:
    botao_widget = tk.Button(
        janela,
        text=botao,
        width=5,
        height=2,
        font=('Arial', 18),
        command=lambda b=botao:
clicar(b)
    )
    botao_widget.grid(row=linha, 
column=coluna, padx=5, pady=5)
    coluna += 1
    if coluna > 3:
        coluna = 0
        linha += 1
janela.mainloop()