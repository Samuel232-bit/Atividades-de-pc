# Importando a biblioteca tkinter.
import tkinter as tk 
from tkinter import messagebox

# Função para converter C em F/ aceitar apenas números e virgula como separador decimal.
def converter(fahrenheit_label):
    try:
        celsius = float(entrada_celsius.get().replace(',', '.'))
        fahrenheit = (celsius * 9/5) + 32
        fahrenheit_label.config(text= f'Fahrenheit: {fahrenheit:.1f}')
    except ValueError:
        messagebox.showerror('Erro', 'Por favor, insira apenas números no campo de entrada.')
        entrada_celsius.delete(0, tk.END)

#criando a janela principal
janela = tk.Tk()
janela.title('Conversor de temperatura')
janela.geometry('640x400')
janela.resizable(width= True, height= True)
janela.configure(bg= 'lightgray')

janela.grid_rowconfigure(0, weight= 0)
janela.grid_columnconfigure(0, weight= 0)
janela.grid_anchor('center')

#label de espaço para colocar uma linha em branco entre os botões e os labels de dados.(só pela organização visual mesmo)
#sla, tive que improvisar, mas funcionou.
label_espaco = tk.Label(janela, text= '', bg= 'lightgray')
label_espaco.grid(row= 4, column= 2)

#criando o label e entrada de dados para Celsius.
label_celsius = tk.Label(janela, text= 'Celsius:', font= ('times new roman', 16), bg= 'lightgray', fg= 'black')
label_celsius.grid(row= 2, column= 2)
entrada_celsius = tk.Entry(janela, font= ('times new roman', 16), bg= 'white', fg= 'black')
entrada_celsius.grid(row= 2, column= 3)

#criando o label para Fahrenheit.
label_fahrenheit = tk.Label(janela, text= 'Fahrenheit: ', font= ('times new roman', 16), bg= 'lightgray', fg= 'black')
label_fahrenheit.grid(row= 3, column= 2)

#criando os botões de converter e limpar.
botao_converter = tk.Button(janela, text= 'Converter', font= ('times new roman', 16), bg= 'white', fg= 'black', command= lambda: converter(label_fahrenheit))
botao_converter.grid(row= 5, column= 2)

botao_limpar = tk.Button(janela, text= 'Limpar', font= ('times new roman', 16), bg= 'white', fg= 'black', command= lambda:
[entrada_celsius.delete(0, tk.END), label_fahrenheit.config(text= 'Fahrenheit: ')])
botao_limpar.grid(row= 5, column= 3)

janela.mainloop()
