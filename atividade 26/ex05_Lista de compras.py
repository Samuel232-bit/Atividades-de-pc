#importando o tkinter
import tkinter as tk
from tkinter import messagebox

#varivaeis para cores e fonte (para não peerder tempo escrevendo um por um)
cor_fundo = 'lightcyan'
cor_text = 'Black'
fonte = 'times new roman'

#função para o botão de adicionar
def adicionar_a_lista():
    item_digitado = adicionar_item.get()

    if item_digitado == '':
        ()
        messagebox.showwarning('Aviso', 'Digite um item antes de adicionar!')
    else:
        lista.insert(tk.END, item_digitado)

#função para o botão de remover
def remover_da_lista():
    selecao = lista.curselection()

    if selecao:
        indice = selecao[0]
        lista.delete(indice)
    else:
        messagebox.showinfo('', 'Selecione um item para apagar')

#função para o botão de apagar a lista inteira
def apagar():
    
    confirma = messagebox.askyesno('atenção', 'certeza que quer apagar toda a lista?')

    if confirma == True:
        lista.delete(0, tk.END)
    else:
        ()

#função para atualizar o label que mostra a quantidade de itens
def atualizar_total():
    numeracao_item = lista.size()
    label_numeracao.config(text=f'itens: {numeracao_item}')

#criando a janela
janela = tk.Tk()
janela.title('lista')
janela.geometry('600x400')
janela.resizable(width = False, height = False)
janela.config(bg = cor_fundo)

#criando o campo da lista
lista = tk.Listbox(janela, exportselection=False, font = (fonte, 16))
lista.pack()

#criando o label que numera o total de itens
label_numeracao = tk.Label(janela, text= 'itens: 0', font=(fonte, 12), bg=cor_fundo, fg=cor_text)
label_numeracao.place(x=50, y=260)

#criando os botões de adicionar, remover e limpar
adicionar_item  = tk.Entry(janela, font = (fonte, '12'), bg = 'white', fg = cor_text)
adicionar_item.place(x= 50, y= 300)

botao_adicionar = tk.Button(janela, text = 'Adicionar', font = (fonte, 12), bg = 'white', fg = cor_text, command = lambda: [adicionar_a_lista(), adicionar_item.delete(0, tk.END), atualizar_total()])
botao_adicionar.place(x= 250, y= 295)

botao_remover = tk.Button(janela, text = 'Remover', font = (fonte, 12), bg = 'white', fg = cor_text, command= lambda: [remover_da_lista(), atualizar_total()])
botao_remover.place(x= 350, y = 295)

botao_limpar_lista = tk.Button(janela, text = 'limpar a lista', font = (fonte, 12), bg = 'white', fg = cor_text, command = lambda: [apagar(), atualizar_total()])
botao_limpar_lista.place(x= 450, y = 295)

janela.mainloop()
