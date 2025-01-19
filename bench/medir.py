import random
import time
from caudal import UNIDADES, analiza, convierte, formatea, mejor

rnd = random.Random(19)
unidades = sorted(UNIDADES)
pares = [(rnd.uniform(0.1, 1000.0), rnd.choice(unidades),
          rnd.choice(unidades)) for _ in range(200000)]
textos = [str(round(x, 3)) + " " + a for x, a, _ in pares]

t = time.perf_counter()
for x, a, b in pares:
    convierte(x, a, b)
print("convierte 200k  %.3fs" % (time.perf_counter() - t))

t = time.perf_counter()
for texto in textos:
    analiza(texto)
print("analiza 200k    %.3fs" % (time.perf_counter() - t))

t = time.perf_counter()
for x, a, b in pares:
    formatea(x, a, 3)
print("formatea 200k   %.3fs" % (time.perf_counter() - t))

t = time.perf_counter()
for x, a, b in pares:
    mejor(x, a)
print("mejor 200k      %.3fs" % (time.perf_counter() - t))
