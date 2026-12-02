#importando as bibliotecas
import tkinter as tk 
from tkinter import messagebox
from tkinter import ttk

#definindo as cores e fontes
fonte = 'times 12'
cor_fundo = 'lightcyan'
cor_entrada = 'lightyellow'
cor_botao = 'lightgray'

#função para identificas os campos obrigatórios e exibir mensagem caso falte algo para preencer
#caso nada falte, exibe a mensagem  de cadastro com as informações preenchidas
def cadastrar():
    campos_faltando = []

    if not entrada_nome.get().strip():
        campos_faltando.append('Nome')
    if not turmas.get():
        campos_faltando.append('Turma')
    if not periodo.get():
        campos_faltando.append('Período')
    if not regras.get():
        campos_faltando.append('Aceito os termos')

    if campos_faltando:
        mensagem = 'Preencha ou selecione os campos: \n'

        mensagem += '\n'.join(campos_faltando)

        messagebox.showwarning('Campos obrigatorios', mensagem)

    else:
        messagebox.showinfo('Cadastro realizado', f'Aluno cadastrado com sucesso!\nNome: {entrada_nome.get()}\nTurma: {turmas.get()}\nPeriodo: {periodo.get()}\nInteresses: {intereses.get()}\nAceito os termos: {regras.get()}')

#função para fechar a janela
def sair():
    confirmar = messagebox.askyesno('Sair', 'Deseja realmente fechar a janela?')

    if confirmar == True:
        janela.destroy()
    else:
        ()

#criando a janela
janela = tk.Tk()
janela.title('Ficha de cadastro de aluno')
janela.geometry('600x400')
janela.resizable(False, False)
janela.configure(bg = cor_fundo)

#campo e label para o nome do aluno
lbl_nome = tk.Label(janela, text = 'Nome completo:', font = (fonte), bg = cor_fundo)
lbl_nome.grid(row = 0, column = 0, padx = 10, pady = 10)

entrada_nome = tk.Entry(janela, font = (fonte), bg = cor_entrada)
entrada_nome.grid(row = 0, column = 1, padx = 10, pady = 10)

#campo e label para a turma do aluno
lbl_turma = tk.Label(janela, text = 'Turma:', font = (fonte), bg = cor_fundo)
lbl_turma.grid(row = 1, column = 0, padx = 10, pady = 10)

turmas = ttk.Combobox(janela, values = ['1MI', '1MA', '1ML'], font = (fonte), state = 'readonly')
turmas.grid(row = 1, column = 1, padx = 10, pady = 10)

#campo e label para o período do aluno
lbl_periodo = tk.Label(janela, text = 'Período:', font = (fonte), bg = cor_fundo)
lbl_periodo.grid(row = 2, column = 0, padx = 10, pady = 10)

periodo = tk.StringVar(value = '')

#campo de seleção do período do aluno
manha = tk.Radiobutton(janela, text = 'Manhã', variable = periodo, value = 'Manhã', font = (fonte), bg = cor_fundo)
manha.grid(row = 2, column = 1, padx = 5, pady = 10)

tarde = tk.Radiobutton(janela, text = 'Tarde', variable = periodo, value = 'Tarde', font = (fonte), bg = cor_fundo)
tarde.grid(row = 2, column = 2, padx = 5, pady = 10)

noite = tk.Radiobutton(janela, text = 'Noite', variable = periodo, value = 'Noite', font = (fonte), bg = cor_fundo)
noite.grid(row = 2, column = 3, padx = 5, pady = 10)

#campo e label para os interesses do aluno
lbl_intereses = tk.Label(janela, text = 'Interesses:', font = (fonte), bg = cor_fundo)
lbl_intereses.grid(row = 3, column = 0, padx = 10, pady = 10)

intereses = tk.StringVar(value = ' ')

#campo de seleção dos interesses do aluno
programacao = tk.Checkbutton(janela, text = 'Programação', variable = intereses, onvalue = 'Programação', offvalue = ' ', font = (fonte), bg = cor_fundo)
programacao.grid(row = 3, column = 1, padx = 5, pady = 10)

redes = tk.Checkbutton(janela, text = 'Redes', variable = intereses, onvalue = 'Redes', offvalue = ' ', font = (fonte), bg = cor_fundo)
redes.grid(row = 3, column = 2, padx = 5, pady = 10)

design = tk.Checkbutton(janela, text = 'Design', variable = intereses, onvalue = 'Design', offvalue = ' ', font = (fonte), bg = cor_fundo)
design.grid(row = 3, column = 3, padx = 5, pady = 10)

#campo para os termos e condições
regras = tk.IntVar(value = 0)

aceito = tk.Checkbutton(janela, text = 'Aceito os termos e condições\n Obrigatório!', variable = regras, font = (fonte), bg = cor_fundo)
aceito.grid(row = 4, column = 0, padx = 10, pady = 10)

#botões de ação
bt_cadastrar = tk.Button(janela, text = 'cadastrar', font = (fonte), bg = cor_botao, command = lambda: cadastrar())
bt_cadastrar.grid(row = 4, column = 1, padx = 10, pady = 10)

bt_limpar = tk.Button(janela, text = 'limpar', font = (fonte), bg = cor_botao, command = lambda: [entrada_nome.delete(0, tk.END), turmas.set(''), periodo.set(''), intereses.set(' '), regras.set(0)])
bt_limpar.grid(row = 4, column = 2, padx = 10, pady = 10)

bt_sair = tk.Button(janela, text = 'sair', font = (fonte), bg = cor_botao, command = lambda: sair())
bt_sair.grid(row = 4, column = 3, padx = 10, pady = 10)

janela.mainloop()
