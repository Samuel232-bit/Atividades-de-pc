#importando o tkinter
import tkinter as tk
from tkinter import messagebox

contador = 0

#criando a janela do contador
janela = tk.Tk()
janela.title('contador de cliques')
janela.geometry(f'360x200')
janela.resizable(width= False, height= False)
janela.config(bg = 'lightcyan')

#Função para aumentar o contador
def atualizar_contador():
    global contador
    contador += 1
    label_contador.config(text=str(contador))

    if contador == 10:
        messagebox.showinfo('10 pontos', 'você atingiu 10 pontos!')
        label_contador.config(fg= 'red')

#Função para zerar o contador
def zerar_contador():
    global contador
    contador = 0
    label_contador.config(text=str(contador))
    label_contador.config(fg= 'black')

#Criando o label para exibir o contador
label_contador = tk.Label(janela, text= str(contador), font= ('times new roman', 40), bg= 'lightcyan', fg= 'black')
label_contador.place(x = 180, y = 50, anchor = 'center')

#Criando os botões para aumentar e zerar o contador
tk.Button(janela, text= '+1', font= ('times new roman', 15), command=atualizar_contador).place(x= 100, y= 150, anchor = 'w')
tk.Button(janela, text= 'zerar', font= ('times new roman', 15), command=zerar_contador).place(x= 260, y= 150, anchor = 'e')

#loop da janela
janela.mainloop()
