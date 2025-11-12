import numpy as np
# Criando um array simples
#arr = np.array([1, 2, 3, 4, 5])
#print(arr)  # [1 2 3 4 5]

# Array de zeros
#zeros = np.zeros(9876987)
#print(zeros)  # [0. 0. 0. 0. 0.]

#arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14])
#print(arr.size)  # 4

#matriz = np.array([[1,2],[3,4]])
#print(matriz.shape)  # (2, 2)

#arr = np.array([1.5, 2.3])
#print(arr.dtype) # float64



#a = np.array([1, 2, 3, 4])
#b = np.array([5, 6, 7, 8])

#print(a + b)  # [ 6  8 10 12]
#print(a * b)  # [ 5 12 21 32]
#print(b - a)  # [4 4 4 4]
#print(b / a)  # [5.  3.  2.33 2.]



#notas = np.array([7.5, 8.0, 6.5, 9.0, 7.0])

#print(np.sum(notas))   # 38.0
#print(np.mean(notas))  # 7.6
#print(np.max(notas))   # 9.0
#print(np.min(notas))   # 6.5


# Loop tradicional (lento)
#resultado = []
#for i in range(len(a)):
#resultado.append(a[i] * 2)

# NumPy (rápido!)
#resultado = a * 2

#arr = np.array([10, 20, 30, 40, 50])

#print(arr[0])   # 10 (primeiro)
#print(arr[-1])  # 50 (último)
#print(arr[2])   # 30 (terceiro)

#arr = np.array([10, 20, 30, 40, 50])

#print(arr[1:4])   # [20 30 40]
#print(arr[:3])    # [10 20 30]
#print(arr[2:])    # [30 40 50]

#matriz = np.array([
# [1, 2, 3],
# [4, 5, 6],
# [7, 8, 9]
#])

# Elemento específico
#print(matriz[1, 2]) # 6

# Linha inteira
#print(matriz[0, :]) # [1 2 3]

# Coluna inteira
#print(matriz[:, 1]) # [2 5 8]

# Submatriz
#print(matriz[0:2, 1:3])
# [[2 3]
# [5 6]]

#import numpy as np

# Criar array com 10 números inteiros aleatórios entre 1 e 20
#arr = np.random.randint(1, 21, 10)

# Mostrar apenas os pares
#pares = arr[arr % 2 == 0]
#print("Array completo:", arr)
#print("Números pares:", pares)

#import numpy as np

# Gerar matriz
#matriz = np.arange(1, 10).reshape(3, 3)

#print("Matriz 3x3:")
#print(matriz)
#print("\nElementos da diagonal principal:")

# Mostrar cada elemento da diagonal com suas coordenadas
#for i in range(3):
#    print(f"Posição ({i},{i}): {matriz[i,i]}")

#import numpy as np

# Criar um array de notas
#notas = np.array([7.5, 8.0, 6.5, 9.0, 5.5, 7.0, 8.5, 6.0, 9.5, 7.0])

# Calcular estatísticas
#media = np.mean(notas)
#maximo = np.max(notas)
#minimo = np.min(notas)

# Exibir resultados
#print("Array de notas:", notas)
#print(f"Média das notas: {media:.2f}")
#print(f"Maior nota: {maximo:.1f}")
#print(f"Menor nota: {minimo:.1f}")

#mport numpy as np

# Gerar 50 números igualmente espaçados entre 0 e 5
#numeros = np.linspace(0, 5, 50)

# Mostrar o primeiro e último elemento
#print("Array com 50 números entre 0 e 5:")
#print(numeros)
#print(f"\nPrimeiro elemento: {numeros[0]}")
#print(f"Último elemento: {numeros[-1]}")