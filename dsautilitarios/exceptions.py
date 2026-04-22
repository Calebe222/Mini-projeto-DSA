# Define a exceção para saldo insuficente em operações de saque
class SaldoInsuficienteError(Exception):

    """Exceção levantada quando uma operação de saque excede o saldo disponível."""

    # construtor da exceção
    def __init__(self, saldo_atual, valor_saque, mensagem="Saldo insuficiente para realizar o saque."):

        # saldo atual da conta no momento do erro
        self.saldo_atual = saldo_atual

        # valor solicitado para saque 
        self.valor_saque = valor_saque

        # mensagem detalhada de erro com saldo atual e valor do saque
        self.mensagem = f"{mensagem} Saldo atual: R${saldo_atual:.2f}, Valor do saque: R${valor_saque:.2f}."

        # chama o construtor da classe Exception com a mensagem
        super().__init__(self.mensagem)

# Define a exceção para operações em contas inexistentes
class ContaInexistenteError(Exception):
    
    """Exceção levantada ao tentar operar em uma conta que não existe."""
    
    # Construtor da exceção
    def __init__(self, numero_conta, mensagem="A conta especificada não foi encontrada."):
        
        # Número da conta que não foi encontrada
        self.numero_conta = numero_conta
        
        # Mensagem detalhada de erro com o número da conta
        self.mensagem = f"{mensagem} Número da conta: {numero_conta}"
        
        # Chama o construtor da classe Exception com a mensagem
        super().__init__(self.mensagem)

     
     
     
