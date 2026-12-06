def function(n):
    fat = 1
    while (n > 1):
          fat = fat * n
          n = n - 1
    return fat

def testa_fatorial():
     if fatorial(1) == 1:
         print("Teste 1 passou")
    else:
         print("Teste 1 não passou")   
     if fatorial(2) == 2:
         print("Teste 2 passou")    