#Importando a biblioteca tkinter
import tkinter as tk

#criando a janela do cartão de visitas
janela = tk.Tk()
janela.title('cartão de visitas')
janela.geometry('360x200')
janela.resizable(width= False, height= False)
janela.config(bg ='lightblue')

#Criando os labels com informações do cartão
tk.Label(janela, text= 'Etec Alberto Santos Dumont', font= ('times new roman', 20, 'bold'), bg= 'lightblue', fg='red',).place(x= 10, y= 30)
tk.Label(janela, text= 'Informática', font= ('times new roman', 15, 'bold'), bg= 'lightblue', fg= 'blue').place(x= 10, y= 70)
tk.Label(janela, text= 'Samuel Alexandre Gomes dos Santos', font= ('times new roman', 15, 'bold'), bg= 'lightblue', fg= 'green').place(x= 10, y= 110)

#Criando o botão de fechar
tk.Button(janela, text= 'fechar', font= ('times new roman', 15,), command= janela.destroy).place(x= 15, y= 150)

#loop da janela para mantela aberta
janela.mainloop()
