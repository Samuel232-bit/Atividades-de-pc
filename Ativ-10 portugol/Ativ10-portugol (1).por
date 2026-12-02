programa
{
	
	funcao inicio()
	{
		real saldo, saque
          saldo = (1000)

          escreva ("Digite o valor de saque desejado: ")
          leia (saque)

          se (saque <= saldo)
          {
          	escreva ("\n Saque Autorizado, retire o dinheiro ")
          } senao
          {
          	escreva ("\n Saque não autorizado, saldo insuficiente ")
          }
	}
}
/* $$$ Portugol Studio $$$ 
 * 
 * Esta seção do arquivo guarda informações do Portugol Studio.
 * Você pode apagá-la se estiver utilizando outro editor.
 * 
 * @POSICAO-CURSOR = 231; 
 * @PONTOS-DE-PARADA = ;
 * @SIMBOLOS-INSPECIONADOS = ;
 * @FILTRO-ARVORE-TIPOS-DE-DADO = inteiro, real, logico, cadeia, caracter, vazio;
 * @FILTRO-ARVORE-TIPOS-DE-SIMBOLO = variavel, vetor, matriz, funcao;
 */