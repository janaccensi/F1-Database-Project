# Projecte Bases de Dades 2025

## Creació Base de Dades
Per tal de construir la base de dades, tenim la carpeta `creacio_basedades`.

Dins de la carpeta hi ha un script Python. Per tal que funcioni s'ha d'instal·lar els requeriments amb:

```bash
pip install -r requirements.txt
```
(Es recomana utilitzar un entorn virtual)
A més, s’ha de canviar l’usuari i contrassenya del fitxer .env per tal que pugui accedir al servidor MySQL que tinguis instal·lat.

Finalment, executa l’arxiu scrapper.py.

## Consultes
Observem també que al directori FitxersProjecte/consultes, hi ha un arxiu queries_projecteBD.sql. Aquest fitxer conté totes les queries necessàries per obtenir les dades per a l’anàlisi. Totes aquestes queries estan explicades en detall a l’informe.

## Anàlisi
Finalment, el directori analisi_dades conté diversos fitxers. En primer lloc, les dades ja analitzades, a la carpeta data. 
per executar l'anàlisi 

```bash
pip install -r requirements.txt
```
(Es recomana utilitzar un entorn virtual)
Si executes el fitxer analisi_std_f1.py, veuràs que es creen més fitxers de dades. Comentar que els gràfics els hem creat utilitzant Python i matplotlib (carpeta graphics).

