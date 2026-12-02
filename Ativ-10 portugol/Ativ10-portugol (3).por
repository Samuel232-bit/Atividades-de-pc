programa
{
	
	funcao inicio()
	{
		real nota_b1, nota_b2, nota_b3, nota_b4
		real total

		escreva ("Digite abaixo as notas de cada bimestre: \n")
		leia (nota_b1)
		leia (nota_b2)
		leia (nota_b3)
		leia (nota_b4)

		total = (nota_b1 + nota_b2 + nota_b3 + nota_b4) / 4

		se (total >= 6)
		{ 
			escreva ("Sua media final foi de ", total, "\n PARABENS!!! você passou ")
		}senao
		{
			escreva ("Sua media final foi de ", total, "\n Infelismente você não passou ")
		}
	}
}
/* $$$ Portugol Studio $$$ 
 * 
 * Esta seção do arquivo guarda informações do Portugol Studio.
 * Você pode apagá-la se estiver utilizando outro editor.
 * 
 * @POSICAO-CURSOR = 373; 
 * @PONTOS-DE-PARADA = ;
 * @SIMBOLOS-INSPECIONADOS = ;
 * @FILTRO-ARVORE-TIPOS-DE-DADO = inteiro, real, logico, cadeia, caracter, vazio;
 * @FILTRO-ARVORE-TIPOS-DE-SIMBOLO = variavel, vetor, matriz, funcao;
 */