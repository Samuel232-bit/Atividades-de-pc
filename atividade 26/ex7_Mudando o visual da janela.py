#importando a biblioteca
import tkinter as tk

#variaveis da fonte e negrito
fonte = 'times new roman'
N = 'bold'

#criando a janela
janela = tk.Tk()
janela.title('Janela personalizavel')
janela.geometry('680x420')
janela.resizable(False, False)

#criando a função para mudar a cor de fundo
def mudar_cor():
    if cor.get() == 'Azul Claro':
        lbl_exemplo.config(bg = 'lightblue')
    elif cor.get() == 'Verde Claro':
        lbl_exemplo.config(bg = 'lightgreen')
    elif cor.get() == 'Amarelo':
        lbl_exemplo.config(bg = 'yellow')
    elif cor.get() == 'Rosa':
        lbl_exemplo.config(bg = 'pink')
    else:
        ()

#criando a função para mudar o tamanho
def mudar_tamanho():
    if tamanho_texto.get() == 12:
        lbl_exemplo.config(font = (fonte, 12))
    elif tamanho_texto.get() == 16:
        lbl_exemplo.config(font = (fonte, 16))
    elif tamanho_texto.get() == 22:
        lbl_exemplo.config(font = (fonte, 22))
    else:
        ()

#função para atualizar o label de escolha
def atualizar_escolha():
    tamanho_escolido = tamanho_texto.get()
    cor_escolido = cor.get()

    if tamanho_escolido == '' or cor_escolido == '':
        lbl_escolha.config(text = 'Tamanho: \n Cor: ')
    else:
        lbl_escolha.config(text = f'Tamanho: {tamanho_escolido} \n Cor: {cor_escolido}')

#função para o botão de restaurar
def restaurar_tudo():
    cor.set(' ')
    tamanho_texto.set(0)

    lbl_exemplo.config(bg='white', font=(fonte, 20))
    lbl_escolha.config(text=' ')

#criando os labels de titulo, texto exemplo e o que mostra a escolha.
lbl_titulo = tk.Label(janela, text='Janela personalizavel', font=(fonte, 25, N))
lbl_titulo.grid(row=0, column=0, columnspan=3, pady=20)

lbl_exemplo = tk.Label(janela, text='esse é meu texto', font=(fonte, 20), bg = 'white')
lbl_exemplo.grid(row=1, column=1, rowspan=4, padx=30)

lbl_escolha = tk.Label(janela, text = ' ', font = (fonte, 15, N))
lbl_escolha.grid(row = 5, column= 1)

#criando os Stringvar cor para o conjunto Radiobutton de cores e tamanho_texto para o conjunto de tamanhos de texto
cor = tk.StringVar(value=' ')
tamanho_texto = tk.IntVar(value= 0)

#conjunto de Radiobutton de cores pro fundo do texto
azul = tk.Radiobutton(janela, text='Azul Claro', font=(fonte, 16, N), variable=cor, value='AzulClaro', command= lambda: [mudar_cor(), atualizar_escolha()]).grid(row=1, column=0, sticky='w', padx=30, pady=5)
verde = tk.Radiobutton(janela, text='Verde Claro', font=(fonte, 16, N), variable=cor, value='VerdeClaro', command= lambda: [mudar_cor(), atualizar_escolha()]).grid(row=2, column=0, sticky='w', padx=30, pady=5)
amarelo = tk.Radiobutton(janela, text='Amarelo', font=(fonte, 16, N), variable=cor, value='Amarelo', command= lambda: [mudar_cor(), atualizar_escolha()]).grid(row=3, column=0, sticky='w', padx=30, pady=5)
rosa = tk.Radiobutton(janela, text='Rosa', font=(fonte, 16, N), variable=cor, value='Rosa', command= lambda: [mudar_cor(), atualizar_escolha()]).grid(row=4, column=0, sticky='w', padx=30, pady=5)

#conjunto Radiobutton para os tamanhos do texto
tk.Radiobutton(janela, text='pequeno: 12', font=(fonte, 12, N), variable=tamanho_texto, value= 12 , command= lambda: [mudar_tamanho(), atualizar_escolha()]).grid(row=1, column=2, sticky='w', padx=30, pady=5)
tk.Radiobutton(janela, text='medio: 16', font=(fonte, 16, N), variable=tamanho_texto, value= 16 , command= lambda: [mudar_tamanho(), atualizar_escolha()]).grid(row=2, column=2, sticky='w', padx=30, pady=5)
tk.Radiobutton(janela, text='grande: 22', font=(fonte, 22, N), variable=tamanho_texto, value= 22 , command= lambda: [mudar_tamanho(), atualizar_escolha()]).grid(row=3, column=2, sticky='w', padx=30, pady=5)

#botão de restaurar as opções
restaurar = tk.Button(janela, text = 'restaurar', font = (fonte, 12, N), command= lambda: restaurar_tudo())
restaurar.grid(row = 6, column= 1)

janela.mainloop()
