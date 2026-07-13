from webscap1 import scap_agrositio
from webscap1 import scap_computrava
from webscap1 import GoB_API
from datetime import datetime
from pathlib import Path

#Consulta la fecha
fecha_ejecucion = datetime.now()
#Da formato a la fecha
formateada = fecha_ejecucion.strftime("%m-%d")
print(f'La fecha es: {formateada}')

#Creamos una carpeta
ruta_carpeta = Path("D:\Basurero" + "\ " +  str(formateada))
ruta_carpeta.mkdir(exist_ok=True)

scap_agrositio(str(formateada), str(ruta_carpeta))
GoB_API(str(formateada), str(ruta_carpeta))
for i in range(4):
    valor = i+1
    print(f'EL VALOR ES {str(valor)}')
    scap_computrava(valor, str(formateada), str(ruta_carpeta))
print("Terminé")
fecha_fin = datetime.now()
duracion = fecha_fin - fecha_ejecucion

print(f'El script duró {duracion}')