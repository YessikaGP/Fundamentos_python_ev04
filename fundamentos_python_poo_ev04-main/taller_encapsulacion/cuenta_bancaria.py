# Taller de encapsulación: Cuenta bancaria

class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.__saldo = saldo  # atributo encapsulado

    def consultar_saldo(self):
        print(f"Saldo actual de {self.titular}: ${self.__saldo}")

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print("Depósito realizado correctamente.")
        else:
            print("El valor debe ser mayor que cero.")

    def retirar(self, valor):
        if valor <= 0:
            print("El valor debe ser mayor que cero.")
        elif valor > self.__saldo:
            print("Saldo insuficiente.")
        else:
            self.__saldo -= valor
            print("Retiro realizado correctamente.")


cuenta1 = CuentaBancaria("Kevin Zapata", 100000)
cuenta1.consultar_saldo()
cuenta1.depositar(50000)
cuenta1.retirar(30000)
cuenta1.consultar_saldo()
