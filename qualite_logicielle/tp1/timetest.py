from array import array
import time

size = 10000000

l = [ 1.0 ] * size
arr = array( 'f', [1.0] * size )

start = time.process_time_ns()
acc = 0.0
for x in arr:
    acc += x
stop = time.process_time_ns()
# Temps d'exécution en millisecondes
duration = stop - start
# Bande passante en GB/s, on multiplie le nombre d'éléments par 8
#(float64) pour obtenir le nombre d'octets, à remplacer par 4 pour les
#tableaux NumPy (float32)
bandwidth = len( arr ) * 8 / duration

print(bandwidth)