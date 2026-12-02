programa
{
	
	funcao inicio()
	{
		inteiro n
		escreva ("escreva um numero de 1 a 7 \n")
		leia (n)

		se (n == 1)
		{
			escreva ("Hoje é domingo")
		}senao
		{
			se (n == 2)
			{
				escreva ("hoje é segunda-feira")
			}senao
			{
				se (n == 3)
				{
					escreva ("hoje é terça-feira")
				}senao
				{
					se (n == 4)
					{
						escreva ("hoje é quarta-feira")
					}senao
					{
						se (n == 5)
						{
							escreva ("hoje é quinta-feira")
						}senao 
						{
							se (n == 6)
							{
								escreva ("hoje é sexta")
							}senao
							{
								se (n == 7)
								{
									escreva ("hoje é sabado")
								}senao
								{
									se (n <= 0 ou n >= 8)
									{
										escreva ("ERRO!!!, NUMERO INVALIDO")
									}
								}
							}
						}
					}
				}
			}
		}
		
	}
}
/* $$$ Portugol Studio $$$ 
 * 
 * Esta seção do arquivo guarda informações do Portugol Studio.
 * Você pode apagá-la se estiver utilizando outro editor.
 * 
 * @POSICAO-CURSOR = 222; 
 * @PONTOS-DE-PARADA = ;
 * @SIMBOLOS-INSPECIONADOS = ;
 * @FILTRO-ARVORE-TIPOS-DE-DADO = inteiro, real, logico, cadeia, caracter, vazio;
 * @FILTRO-ARVORE-TIPOS-DE-SIMBOLO = variavel, vetor, matriz, funcao;
 */