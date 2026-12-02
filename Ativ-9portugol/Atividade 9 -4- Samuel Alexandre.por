programa {
  funcao inicio() {
    //variaveis
    inteiro total_pessoas
    real total_renda, ingreso_popular, ingreso_geral, ingreso_arquibancadas, ingreso_cadeira
    real valor_p, valor_g, valor_a, valor_c
    real preco_p, preco_g, preco_a, preco_c 
    //entrada de dados
    escreva ("Numero de pessoas que compraram ingreso \n")
    leia (total_pessoas)
    //definindo os ingresos
    preco_p = 5.00
    preco_g = 10.00
    preco_a = 20.00
    preco_c = 30.00
    //procesamento 
    valor_p = 0.10 * total_pessoas
    valor_g = 0.50 * total_pessoas
    valor_a = 0.30 * total_pessoas
    valor_c = 0.10 * total_pessoas
    // total de cada ingreso
    ingreso_popular = valor_p * preco_p
    ingreso_geral = valor_g * preco_g
    ingreso_arquibancadas = valor_a * preco_a
    ingreso_cadeira = valor_c * preco_c
    total_renda = ingreso_popular + ingreso_geral + ingreso_arquibancadas + ingreso_cadeira
    // Saida de resposta
    escreva ("\n ===================================")
    escreva ("\n A renda total é de : ", total_renda)
    escreva ("\n ===================================")
  }
}

/* $$$ Portugol Studio $$$ 
 * 
 * Esta seção do arquivo guarda informações do Portugol Studio.
 * Você pode apagá-la se estiver utilizando outro editor.
 * 
 * @POSICAO-CURSOR = 1027; 
 * @PONTOS-DE-PARADA = ;
 * @SIMBOLOS-INSPECIONADOS = ;
 * @FILTRO-ARVORE-TIPOS-DE-DADO = inteiro, real, logico, cadeia, caracter, vazio;
 * @FILTRO-ARVORE-TIPOS-DE-SIMBOLO = variavel, vetor, matriz, funcao;
 */