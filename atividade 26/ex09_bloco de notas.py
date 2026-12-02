import tkinter as tk 
from tkinter import messagebox

fonte = 'times 12'
cor_fundo = 'lightcyan'

def maiusculas():
    conteudo = texto.get('1.0', 'end-1c')
    texto.delete('1.0', 'end-1c')
    texto.insert('1.0', conteudo.upper())

    if len(conteudo) == 0:
        messagebox.showwarning('Aviso', 'Não há texto para converter em maiúsculas.')
    else:
        texto.delete('1.0', 'end-1c')
        texto.insert('1.0', conteudo.upper())

def limpar():
    confirmar = messagebox.askyesno('Limpar', 'Deseja realmente limpar o texto?')

    if confirmar == False:
        ()
    else:
        texto.delete('1.0', 'end-1c')

def sair():
    confirmar_sair = messagebox.askyesno('Sair', 'Deseja realmente sair do bloco de notas?')
    if confirmar_sair:
        janela.destroy()

def mostrar_palavras():
    conteudo = texto.get('1.0', 'end-1c')
    palavras = conteudo.split()
    num_palavras = len(palavras)
    num_caracteres = len(conteudo)

    if num_palavras == 0 or num_caracteres == 0:
        messagebox.showwarning('Aviso', 'Não há palavras ou caracteres no texto.')
    else:
        messagebox.showinfo('Contagem de palavras', f'Número de palavras: {num_palavras}, Número de caracteres: {num_caracteres}')


janela = tk.Tk()
janela.title('Bloco de Notas')
janela.geometry('400x400')
janela.resizable(False, False)
janela.configure(bg=cor_fundo)

texto = tk.Text(janela, width = 50, height = 12, font = fonte)
texto.pack(pady = 20)

bt_mostrar_palavras = tk.Button(janela, text = 'Contar Palavras', font = (fonte), command = lambda: mostrar_palavras())
bt_mostrar_palavras.place (x = 25, y = 300)

bt_maiusculas = tk.Button(janela, text = 'Maiúsculas', font = (fonte), command = lambda: maiusculas())
bt_maiusculas.place(x= 150, y = 300)

bt_limpar = tk.Button(janela, text = 'limpar', font = (fonte), command = lambda: limpar())
bt_limpar.place(x = 250, y = 300)

bt_sair = tk.Button(janela, text = 'Sair', font = (fonte), command = lambda: sair())
bt_sair.place(x = 350, y = 300)

janela.mainloop()
