#importando o tkinter.
import tkinter as tk
from tkinter import messagebox

#definindo cores/fontes com variaveis 
cor_fundo = 'lightcyan'
cor_text = 'black'
font_texto = 'times new roman'

#função para verificar e validar ou não a senha e usuario.
def validar ():
    usuario_digitado = entrada_usuario.get()
    senha_digitada = entrada_senha.get()

    #usuario e senhas coretas:
    usuario_certo = 'Aluno'
    senha_certa = '1234'

    if usuario_digitado == '' or senha_digitada == '':
        messagebox.showwarning('Atenção!', 'Preencha todos os campos!')
                               
    elif usuario_digitado != usuario_certo or senha_digitada != senha_certa:
        messagebox.showerror ('Atenção!', 'Usuario ou senha incoretos')

    else:
        messagebox.showinfo('Sucesso!', f'Bem vindo(a), {usuario_certo}!')

#criando a janela.
janela = tk.Tk()
janela.title('Tela de Login')
janela.geometry('600x400')
janela.resizable(width = False, height = False)
janela.config(bg = cor_fundo)

espaco = tk.Label(janela, text = '', bg = cor_fundo)
janela.grid_anchor('center')

#colocando os campos: usuario e senha
label_usuario = tk.Label(janela, text= 'Usuário: ', font= (font_texto, 15, 'bold'), bg = cor_fundo, fg = cor_text)
label_usuario.grid(row = 2, column = 2)
entrada_usuario = tk.Entry(janela, font = (font_texto, 12), bg = 'white', fg = cor_text)
entrada_usuario.grid(row = 2, column= 3)

label_senha = tk.Label(janela, text = 'senha: ', font = (font_texto, 15, 'bold'), bg = cor_fundo, fg = cor_text)
label_senha.grid(row = 3, column = 2)
entrada_senha = tk.Entry(janela, show = '*', font = (font_texto, 12), bg = 'white', fg = cor_text)
entrada_senha.grid(row = 3, column = 3)

#criando os botões: entrar e limpar 
botao_entrar = tk.Button(janela, text = 'Entrar', font = (font_texto, 15), fg = cor_text, command= lambda: validar ())
espaco.grid(row = 4, column = 1)
botao_entrar.grid (row = 5, column = 2)

botao_limpar = tk.Button(janela, text = 'Limpar', font =(font_texto, 15), fg = cor_text, command= lambda: [entrada_usuario.delete(0, tk.END), entrada_senha.delete (0, tk.END)])
espaco.grid(row = 4, column= 2)
botao_limpar.grid (row = 5, column= 3)

janela.mainloop()
