programa
{
	funcao inicio()
	{
		// Declaração de variáveis
		real salario_atual, novo_salario
		// Entrada de dados
		escreva("Digite o salário atual do funcionário: R$ ")
		leia(salario_atual)
		novo_salario = salario_atual * 1.15
		// Saída de dados
		escreva("O novo salário com reajuste de 15% é: R$ ", novo_salario)
	}
}