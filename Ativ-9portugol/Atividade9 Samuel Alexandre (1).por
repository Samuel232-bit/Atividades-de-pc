programa
{
	funcao inicio()
	{
		// Variáveis
		inteiro empregados, bicicletasVendidas, i
		real salarioMinimo, custoBicicleta, somaCustoTotal = 0.0
		real comissaoTotal, comissaoIndividual, salarioFinal
		real receitaTotal, gastoTotalSalarios, lucroLiquido = 0.00

		// Entrada de dados básicos
		escreva("Número de empregados: \n")
		leia(empregados)
		escreva("Valor do salário-mínimo: R$ ")
		leia(salarioMinimo)
		escreva("Quantidade de bicicletas vendidas: ")
		leia(bicicletasVendidas)

		// ler o valor de cada bicicleta individualmente
		para (i = 1; i <= bicicletasVendidas; i++)
		{
			escreva("Digite o custo da bicicleta nº ", i, ": R$ ")
			leia(custoBicicleta)
			somaCustoTotal = somaCustoTotal + custoBicicleta
		}

		// Cálculos
		
		receitaTotal = somaCustoTotal * 1.50
		
		comissaoTotal = somaCustoTotal * 0.15
		comissaoIndividual = comissaoTotal / empregados
		salarioFinal = (2 * salarioMinimo) + comissaoIndividual
		gastoTotalSalarios = (2 * salarioMinimo * empregados) + comissaoTotal
		lucroLiquido = receitaTotal - somaCustoTotal - gastoTotalSalarios

		// Exibição
		escreva("\n===============================")
		escreva("\nSalário final por empregado: R$ ", salarioFinal)
		escreva("\nFaturamento bruto: R$ ", receitaTotal)
		escreva("\nLucro líquido da loja: R$ ", lucroLiquido)
		
		// Alerta de prejuízo
		se (lucroLiquido < 0) {
			escreva("\nAVISO: A loja operou com PREJUÍZO neste mês!")
		}
		escreva("\n===============================\n")
	}
}
/* $$$ Portugol Studio $$$ 
 * 
 * Esta seção do arquivo guarda informações do Portugol Studio.
 * Você pode apagá-la se estiver utilizando outro editor.
 * 
 * @POSICAO-CURSOR = 1483; 
 * @PONTOS-DE-PARADA = ;
 * @SIMBOLOS-INSPECIONADOS = ;
 * @FILTRO-ARVORE-TIPOS-DE-DADO = inteiro, real, logico, cadeia, caracter, vazio;
 * @FILTRO-ARVORE-TIPOS-DE-SIMBOLO = variavel, vetor, matriz, funcao;
 */