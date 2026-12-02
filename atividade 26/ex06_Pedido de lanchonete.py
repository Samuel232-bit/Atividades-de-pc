#importando a biblioteca
import tkinter as tk
from tkinter import messagebox

#criando as variaveis de cores e fonte
cor_fundo = 'lightcyan'
cor_texto = 'black'
cor_botao = 'white'
fonte = 'times new roman'

#função para calcular o total do pedido
def calcular_total():
    total = 0

    if var_hamburguer.get() == 1:
        total += 18.00
    if var_batata.get() == 1:
        total += 10.00
    if var_refrigerante.get() == 1:
        total += 6.00
    if var_suco.get() == 1:
        total += 7.00

    if total == 0:
        messagebox.showwarning('Aviso!', 'Selecione pelo menos 1 item antes de finalizar')
    else:
        valor_formatado = f"{total:.2f}".replace(".", ",")
        lbl_total.config(text=f"Total: R$ {valor_formatado}")

#função para apagar o pedido anterior
def novo_pedido():
    var_hamburguer.set(0)
    var_batata.set(0)
    var_refrigerante.set(0)
    var_suco.set(0)

    lbl_total.config(text="")

#criando a janela
janela = tk.Tk()
janela.title('cardapio')
janela.geometry('400x550')
janela.resizable(width = False, height = False)
janela.config(bg = cor_fundo)

#criando os labels titulo e de total
label_titulo = tk.Label(janela, text = 'Cardapio da lanchonete:', font = (fonte, 20, 'bold'), bg = cor_fundo, fg = cor_texto)
label_titulo.place(x= 50, y = 50)

lbl_total = tk.Label(janela, text = '', font = (fonte, 16, 'bold'), bg = cor_fundo, fg = cor_texto)
lbl_total.place(x = 50, y= 400)

#criando o indentificador se foi marcado ou não
var_hamburguer = tk.BooleanVar()
var_batata = tk.BooleanVar()
var_refrigerante = tk.BooleanVar()
var_suco = tk.BooleanVar()

#criando as caixas de marcar
chk_hamburguer = tk.Checkbutton(janela, text = 'Hamburguer : R$ 18,00', font = (fonte, 12, 'bold'), bg = cor_fundo, fg= cor_texto, variable= var_hamburguer)
chk_hamburguer.place(x= 50, y= 100)

chk_batata = tk.Checkbutton(janela, text = 'Batata frita : R$ 10,00', font = (fonte, 12, 'bold'), bg = cor_fundo, fg= cor_texto, variable= var_batata)
chk_batata.place(x= 50, y= 150)

chk_refigerante = tk.Checkbutton(janela, text = 'Refrigerante : R$ 6,00', font = (fonte, 12, 'bold'), bg = cor_fundo, fg= cor_texto, variable= var_refrigerante)
chk_refigerante.place(x= 50, y= 200)

chk_suco = tk.Checkbutton(janela, text = 'Suco : R$ 7,00', font = (fonte, 12, 'bold'), bg = cor_fundo, fg= cor_texto, variable= var_suco)
chk_suco.place(x= 50, y= 250)

#criando os botões total e novo pedido
botao_total = tk.Button(janela, text = 'Calcular total', font = (fonte, 12, 'bold'), bg = cor_botao, fg= cor_texto, command= lambda: calcular_total())
botao_total.place(x = 50, y = 350)

botao_novo = tk.Button(janela, text = 'Novo pedido', font = (fonte, 12, 'bold'), bg = cor_botao, fg= cor_texto, command= lambda: novo_pedido())
botao_novo.place(x = 250, y = 350)

janela.mainloop()
