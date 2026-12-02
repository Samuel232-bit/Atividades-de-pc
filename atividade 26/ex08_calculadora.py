import tkinter as tk
from tkinter import messagebox

fonte = 'times new roman'
tamanho = '12'
cor_fundo = 'lightcyan'
N = 'bold'

def ler_numeros(operacao):
    if not entrada_1.get().strip() or not entrada_2.get().strip():
        messagebox.showerror('Atenção!', 'Algum campo não está preenchido')
        return

    try:
        valor_1 = float(entrada_1.get())
        valor_2 = float(entrada_2.get())
    except ValueError:
        messagebox.showerror('Valor inválido!', 'Use apenas números.')
        return

    # Executa a operação escolhida
    if operacao == '+':
        resultado = valor_1 + valor_2
        lbl_resultado.config(text = f'R: {resultado}')
    elif operacao == '-':
        resultado = valor_1 - valor_2
        lbl_resultado.config(text = f'R: {resultado}')
    elif operacao == 'x':
        resultado = valor_1 * valor_2
        lbl_resultado.config(text = f'R: {resultado}')
    elif operacao == '÷':
        if valor_2 != 0:
            resultado = valor_1 / valor_2
            lbl_resultado.config(text = f'R: {resultado}')
        else:
            messagebox.showwarning('Inválido!', 'Divisão por zero é impossível')

janela = tk.Tk()
janela.title('Calculadora')
janela.geometry('400x400')
janela.resizable(False, False)
janela.config(bg = cor_fundo)

entrada_1 = tk.Entry(janela, font = (fonte, tamanho, N))
entrada_1.place(x= 120, y= 100)

entrada_2 = tk.Entry(janela, font = (fonte, tamanho, N))
entrada_2.place(x= 120, y= 150)

numero_1 = tk.Label(janela, text = '1º número: ', font = (fonte, tamanho, N), bg = cor_fundo)
numero_1.place(x= 40, y= 100)

numero_2 = tk.Label(janela, text = '2º número: ', font = (fonte, tamanho, N), bg= cor_fundo)
numero_2.place(x= 40, y= 150)

botoes_operacao = tk.Frame(janela, bg=cor_fundo)
botoes_operacao.place(x= 300, y= 50)

bt_soma = tk.Button(botoes_operacao, text= '+', font = (fonte, 10, N), width= 3, height= 2, command= lambda: ler_numeros('+'))
bt_subtracao = tk.Button(botoes_operacao, text= '-', font = (fonte, 10, N), width= 3, height= 2, command= lambda: ler_numeros('-'))
bt_multiplicacao = tk.Button(botoes_operacao, text= 'x', font = (fonte, 10, N), width= 3, height= 2, command= lambda: ler_numeros('x'))
bt_divisao = tk.Button(botoes_operacao, text= '÷', font = (fonte, 10, N), width= 3, height= 2, command= lambda: ler_numeros('÷'))

bt_soma.pack()
bt_subtracao.pack()
bt_multiplicacao.pack()
bt_divisao.pack()

frame_R_L = tk.Frame(janela, bg = cor_fundo)
frame_R_L.place(x= 200, y= 300, anchor= 'center')

lbl_resultado = tk.Label(frame_R_L, text = '', font = (fonte, tamanho, N), bg= cor_fundo)
lbl_resultado.pack()

bt_limpar = tk.Button(frame_R_L, text = 'Limpar', font = (fonte, tamanho, N), command= lambda: [entrada_1.delete(0, tk.END), entrada_2.delete(0, tk.END), lbl_resultado.config(text = '')])
bt_limpar.pack()

janela.mainloop()
