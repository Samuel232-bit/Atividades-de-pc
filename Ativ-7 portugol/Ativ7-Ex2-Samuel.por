programa {
  funcao inicio() {
    cadeia modelo
    real kmPercorido, gastoDeCombustivel = 0.0
    escreva("Qual o modelo do veiculo? ")
    leia (modelo)
    escreva ("quantos Km foram percoridos? ")
    leia (kmPercorido)
    escreva ("quanto de gasolina ou disel foi gasto nesse periodo? ")
    leia (gastoDeCombustivel)
    escreva ("A quantidade media de combustivel é de aproximadamente ", kmPercorido / gastoDeCombustivel, " Km por litro")
    
  }
}
