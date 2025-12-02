'''

Calcular el balance futuro usando una tasa variable por período.

'''

# Código

# Tenemos un balance y una lista de tasas que puede incluir perdidas
balance = 1000
tasas = [0.03, 0.015, 0.05, -0.01] 

for t in tasas:
    '''
    Vamos tasa por tasa y utilizamos *= para multiplicar por 1 + la tasa y
    asignarselo al balance de regreso
    '''
    balance *= (1 + t)

print("Balance final:", round(balance, 2))

'''

Este es un ejercicio útil para revisar un cálculo simple de como se realizaría
el calculo de un balance futuro con Python vanilla.

'''
