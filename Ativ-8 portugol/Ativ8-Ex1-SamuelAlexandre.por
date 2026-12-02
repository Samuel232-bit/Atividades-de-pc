programa
{
	
	funcao inicio()
	{
	//variaveis
		real a, b, c, d, media
		escreva ("Digite abaixo suas notas: \n")
		leia (a)
		leia (b)
		leia (c)
		leia (d)
		media = ((a + b + c + d) / 4)
		// definir valor maximo por nota
		se (a > 10 ou b > 10 ou c > 10 ou d > 10) 
		{
			escreva ("invaldo!\n Os numeros maximos por nota são 10") 
		}
		senao
		{
			//Mensagens personalizadas dependendo das notas
		
		se (media <= 4)
		{
			escreva ("A sua nota final é: ", media, " deve melhorar ")
		}
		senao se (media <= 6)
		{
			escreva ("sua nota final é: ", media, " ok")
		}
		senao se (media <= 10)
		{
			escreva ("sua nota final é: ", media, " muito bom!!!")
		}
		}
	}
}