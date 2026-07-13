import requests
from bs4 import BeautifulSoup
import time
import pandas as pd
import csv
import os


def scap_agrositio(fecha = '29 de febrero', ruta = 'D:\Basurero'):
    '''Esta función realiza un scrappeo sobre la página de vacantes de agrositio
    la primer variable que se pide es la fecha del día, la segunda es la ruta en la que se busca que se deposite el csv'''
    url = 'https://hiringroom.com/api/vacancies/get_vacancy_list_frame/agrositio' #Dejamos una URL. Importante, la URL no es de agrositio sino de hiringroom porque realmente la alojan en otra página
    header = {
        'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36'
    } #Ponemos nuestro header para que el sitio no bloquee la conexión por ser automatizada
    respuesta = requests.get(url, headers= header)

    if respuesta.status_code == 200: #Código 200 es que conectó re piola
        soup = BeautifulSoup(respuesta.text, 'html.parser') #Metemos en soup todo el html
        vacantes_list = soup.find_all('li', class_='vacantes') #Del html agarramos específicamente las partes que empiezan con <li>, donde están las vacantes, y con ello hacemos una lista de vacantes
        vac_list = [] #las 2 variables se llaman parecido porque soy un estúpido sin imaginación, esta va a ser la lista de datos, la otra es la que hay que usar 
        for vacante in  vacantes_list:
            titulo_tag = vacante.find('h3')
            enlace_tag = vacante.find('a', class_='vacancy_link')  #muy importante, extraemos el enlace. Además extraemos más información
            ubicacion_tag = vacante.find('p', class_='location')
            rubro_tag = vacante.find('p', class_='category')
            jornada_modalidad_tag = vacante.find('span')
            if titulo_tag: #Si encontró algún título saltamos al segundo nivel de scrappeo, debido a que se ingresan por links
                enlace = enlace_tag.get('href')
                url_sp = 'https:' + enlace #agarramos el enlace tomado anteriormente, le agregamos el https: que no nos lo da y generamos un nuevo link
                
                respuesta_sp = requests.get(url_sp, headers= header) #entramos al link de la vacante en concreto, repetimos
                if respuesta_sp.status_code == 200:
                    soup_sp = BeautifulSoup(respuesta_sp.text, 'html.parser')
                    descripcion_tag = soup_sp.find('div', class_='main__description') #acá por sencillez nos vamos a llevar el html entero
                    titulo = titulo_tag.text.strip()
                    if descripcion_tag: #esto lo agregué para saber si funcionó
                        descripcion_texto = descripcion_tag.get_text(separator='|', strip=True)
                        print(f"{titulo}: exitoso")
                    else:
                        print(f"Nada encontrado en {titulo}")
                else:
                    print (f'error {respuesta_sp.status_code}')
                ubicacion = ubicacion_tag.text.strip()
                rubro = rubro_tag.text.strip()
                jornada = jornada_modalidad_tag.text.strip()
                diccionario_temporal = {
                    'titulo': titulo,
                    'enlace': enlace,
                    'ubicacion': ubicacion,
                    'rubro': rubro,
                    'jornada': jornada,
                    'descripcion': descripcion_texto
                }

                print("Escribiendo los datos a mano...")
                time.sleep(2) #esto es para que no nos bloquee la IP, sino cagamos
                vac_list.append(diccionario_temporal)

            else:
                print("no encontré nada")
        titulo_df = ruta + "\ " + "Agrositio " + fecha +".csv"
        df = pd.DataFrame(vac_list)
        df.to_csv(titulo_df, index=False)

    else:
        print (f'error {respuesta.status_code}')

def GoB_API(fecha = '29 de febrero', ruta = 'D:\Basurero'):
    '''Esta función realiza una petición a la API de Get on Board
    la primer variable que se pide es la fecha del día, la segunda es la ruta en la que se busca que se deposite el csv'''
    url = "https://www.getonbrd.com/api/v0/search/jobs" #Dejamos una URL para la API
    parametros = { #acá en vez del header, como no estamos haciendo nada ilegal, vamos a simplemente mandar los parámetros que queremos pedir
        "query": "Data Analyst",
        "per_page": 120,  # Resultados por página El máximo es 120, vamos a extraer eso. Quizás se repitan ofertas, pero usar un bucle while para limitarlas no me gustaba porque implicaba más peticiones y un riesgo de que bloqueen la IP
        "page": 1,       # Número de página
        "expand": '["company"]' # Incluye detalles de la empresa
    }

    try:
        # Realizar la petición GET
        respuesta = requests.get(url, params=parametros)
        respuesta.raise_for_status() # Lanza excepción si el código de estado no es 200
        
        # Convertir la respuesta a un diccionario de Python
        datos = respuesta.json()
        trabajos_lista = []
        # Extraer y mostrar los datos
        for trabajo in datos.get("data", []):
            atributos = trabajo.get("attributes", {})
            titulo = atributos.get("title")
            es_remoto = atributos.get("remote")
            modalidad = "Remoto" if es_remoto else "Presencial/Híbrido"
            
            print(f"Puesto: {titulo} | Modalidad: {modalidad}")

            trabajos_lista.append(atributos)
        
        if trabajos_lista:
            nombre_archivo = os.path.join(ruta, f'GoB {fecha}.csv')
            with open(nombre_archivo, mode='w', newline='', encoding='utf-8') as archivo_csv:
                columnas = trabajos_lista[0].keys()
                escritor = csv.DictWriter(archivo_csv, fieldnames = columnas)
                escritor.writeheader()
                escritor.writerows(trabajos_lista)

            print(f'Archivo guardado en: {nombre_archivo}')
        #esta función la hizo en su mayoría gémini, claramente me humilló con el método de guardado de archivo
        #me hace importar más librerías, pero no soy quien para cuestionar esa elegancia de guardado
    except requests.exceptions.RequestException as e:
        print(f"Error de conexión: {e}")

def scap_computrava(valor ,fecha = '29 de febrero', ruta = 'D:\Basurero'):
    '''Esta función realiza un scrappeo sobre la página de vacantes de computrabajos
    la primer variable que se pide es la fecha del día, la segunda es la ruta en la que se busca que se deposite el csv, la tercera va a indicar el link donde se extraerá'''
    links = {
        1 : 'https://ar.computrabajo.com/trabajo-de-analista-de-datos-en-buenos-aires',
        2 : 'https://ar.computrabajo.com/trabajo-de-analista-de-datos-en-buenos-aires?p=2',
        3 : 'https://ar.computrabajo.com/trabajo-de-tecnico-en-laboratorio-en-buenos-aires',
        4 : 'https://ar.computrabajo.com/trabajo-de-tecnico-en-laboratorio-en-buenos-aires?p=2'
    }

    url = links[valor]
    header = {
        'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36'
    } #Ponemos nuestro header para que el sitio no bloquee la conexión por ser automatizada
    respuesta = requests.get(url, headers= header)

    if respuesta.status_code == 200: #Código 200 es que conectó re piola
        soup = BeautifulSoup(respuesta.text, 'html.parser') #Metemos en soup todo el html
        print (f'Conectó re piola bro')
        vacantes_list = soup.find_all('article', class_='box_offer') #Del html agarramos todo y vamos a agarrar los links de las vacantes, que visualmente quedan escondidos
        vac_list = []
        for vacante in  vacantes_list:
            enlace_tag = vacante.find('a', class_='js-o-link')  #extraemos el enlace
            if enlace_tag: #Si encontró algún enlace saltamos al segundo nivel de scrappeo
                enlace = enlace_tag.get('href')
                empresa_tag = vacante.find('a', class_='t_ellipsis') 
                modalidad_tag = vacante.find('span', class_='i_home_office')
                ubicacion_tag = vacante.find('span', class_='mr10')
                url_sp = 'https://ar.computrabajo.com' + enlace #agarramos el enlace tomado anteriormente, le agregamos el link de la página para crear el link real

                respuesta_sp = requests.get(url_sp, headers= header) #entramos al link de la vacante en concreto, repetimos
                if respuesta_sp.status_code == 200:
                    #print(f'{url_sp}')
                    #print(f"Estado de conexión al detalle: {respuesta_sp.status_code}")
                    soup_sp = BeautifulSoup(respuesta_sp.text, 'html.parser')
                    #acá por sencillez nos vamos a llevar el html por partes porque nos lo separan
                    #with open("pagina_real.html", "w", encoding="utf-8") as f:
                    #    f.write(soup_sp.prettify())
                    requisitos_tag = soup_sp.find('ul', class_='disc')
                    salario_tag = soup_sp.select_one('.i_money')
                    #Acá se está poniendo peliaguda la cosa, vamos a probar distintos métodos para tomar la descripción
                    descripcion_tag = soup_sp.select_one('[description-offer]')
                    
                    titulo = enlace_tag.text.strip()
                    print(f'Leyendo {titulo}')
                    try:
                        empresa = empresa_tag.text.strip()
                    except:
                        empresa = 'N/A'
                        print(f"Sin empresa")
                    try:
                        modalidad = modalidad_tag.text.strip()
                    except:
                        modalidad = 'N/A'
                        print(f"Sin modalidad")
                    try:
                        requisitos = requisitos_tag.get_text(separator=' | ', strip=True)
                    except:
                        requisitos = 'N/A'
                        print(f"Sin requisitos")
                    try:
                        descripcion_texto = descripcion_tag.get_text(separator=' | ', strip=True)
                    except:
                        print(f"Sin descripción")
                        descripcion_texto = "N/A"
                    try:
                        salario = salario_tag.parent.get_text(strip=True)
                    except:
                        salario = "N/A"
                        print(f"Sin salario")
                    try:
                        ubicacion = ubicacion_tag.text.strip()
                    except:
                        ubicacion = "N/A"

                else:
                    print (f'error {respuesta_sp.status_code}')
                diccionario_temporal = {
                    'titulo': titulo,
                    'empresa': empresa,
                    'ubicacion': ubicacion,
                    'modalidad': modalidad,
                    'requisitos': requisitos,
                    'descripcion': descripcion_texto,
                    'salario': salario,
                    'enlace' : url_sp
                }

                print("Escribiendo los datos a mano...")
                time.sleep(2) #esto es para que no nos bloquee la IP, sino cagamos
                vac_list.append(diccionario_temporal)

            else:
                print("no encontré nada")
        titulo_df = ruta + "\ " + "Computrabajo " + fecha + "-" + str(valor) + ".csv"
        df = pd.DataFrame(vac_list)
        df.to_csv(titulo_df, index=False)

    else:
        print (f'error {respuesta.status_code}')



