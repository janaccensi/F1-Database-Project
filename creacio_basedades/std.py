import numpy as np

datos = [200, 500]
desviacion_estandar = np.std(datos)  # Por defecto, es la población
# Para la muestra (n-1 en el denominador):
desviacion_estandar_muestra = np.std(datos, ddof=1)


print(f"Desviación estándar (población): {desviacion_estandar}")