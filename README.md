# Scraper-laboral-con-python

Realicé este scraper utilizando python para extraer datos de 3 páginas laborales distintas: agrositio, computrabajo y getonbrd (este último técnicamente no es scrapeo porque tiene API). El script fue configurado en windows para ejecutarse automáticamente cada viernes durante 6 meses, y así recolectó información laboral cada semana.

Requisitos:
-datetime
-pathlib
-BeautifulSoup
-time
-pandas
-requests

Webscrap1.py utiliza pandas y BeautifulSoup para crear las 3 funciones de scraping, mientras que scrapeador.py se encarga de ejecutar esas funciones.
Por lo tanto, el ejecutable es scrapeador.py, el cual ejecutará las funciones de webscrap1.py que realizarán sus lecturas y guardarán los datos recolectados en un CSV.
