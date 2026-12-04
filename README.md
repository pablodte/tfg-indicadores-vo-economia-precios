# ¿Qué anticipa el vehículo de ocasión sobre la economía española que no anticipa el vehículo nuevo?

Repositorio del Trabajo de Fin de Grado de Pablo Domínguez Tejada (Grado en Business Analytics, Universidad Francisco de Vitoria, curso 2026-27): *¿Qué anticipa el vehículo de ocasión sobre la economía española que no anticipa el vehículo nuevo? Indicadores adelantados, fijación de precios y decisiones de compra, precio y stock en un concesionario*.

Estado: anteproyecto (diciembre de 2026). El repositorio contiene la muestra de los datos que se van a usar, su diccionario de variables y los scripts que descargan cada fuente. El código de la ingeniería y del análisis del dato se añadirá durante el curso.

## Contenido

- `datos/muestra/`: una carpeta por fuente con la muestra o la serie descargada, `propios/` con la muestra anonimizada de los datos propios, y `procedencia.csv`, que anota de dónde y cuándo se descargó cada archivo y qué se hizo con él.
- `docs/`: el diccionario de variables ([`diccionario_de_variables.md`](docs/diccionario_de_variables.md) y su versión en CSV), el catálogo de series temporales, el diseño de registro oficial de la DGT y sus tablas de códigos.
- `src/descarga/`: un script por fuente. Cada uno descarga el fichero original, genera el archivo de `datos/muestra/` y actualiza la procedencia. La excepción es coches.net: sus cifras están dentro de gráficos y se han transcrito a mano, así que su script descarga los PDF y comprueba la transcripción.
- `src/generar_diccionario.py`: genera el diccionario a partir de los archivos anteriores.

## Fuentes públicas incluidas

Todas son fuentes oficiales de acceso libre. No se usan datos de Kaggle ni de repositorios compartidos.

- **DGT, microdatos de transferencias y matriculaciones de vehículos.** Muestra aleatoria de 1.000 registros de cada fichero mensual, para el primer mes publicado (diciembre de 2014) y el último disponible (octubre de 2026). Los cuatro ficheros de origen tienen entre unos 100.000 y 400.000 registros cada uno y se descargan con el script. Objetivos 1 y 2. Origen: [transferencias](https://www.dgt.es/menusecundario/dgt-en-cifras/dgt-en-cifras-resultados/dgt-en-cifras-detalle/Microdatos-de-Transferencias-de-Vehiculos-mensual/) y [matriculaciones](https://www.dgt.es/menusecundario/dgt-en-cifras/dgt-en-cifras-resultados/dgt-en-cifras-detalle/Microdatos-de-Matriculaciones-de-Vehiculos-mensual/).
- **INE.** Series completas de PIB y gasto en consumo final de los hogares (contabilidad trimestral, índices de volumen ajustados de estacionalidad y calendario, desde 1995), IPC general (desde 2002), IPC de automóviles de segunda mano (desde enero de 2017), coste salarial por trabajador (desde 2000) e índice de precios de la vivienda (desde 2007). Objetivos 1 a 3. Origen: [INEbase](https://www.ine.es/jaxiT3/Tabla.htm?t=67824), a través de su API.
- **Seguridad Social.** Afiliación media mensual por provincia, total de regímenes, de enero de 2012 a octubre de 2026. Objetivo 1. Origen: [estadísticas de afiliados en alta laboral](https://w6.seg-social.es/PXWeb/pxweb/es/Afiliados%20en%20alta%20laboral/).
- **Banco de España.** Saldo de préstamos para consumo a los hogares (desde diciembre de 1994) y tipo de interés de las nuevas operaciones de crédito al consumo (desde enero de 2003). Objetivo 1. Origen: Boletín Estadístico, tablas 3.21 y 19.4.
- **OCDE.** Indicador adelantado compuesto de España, amplitud ajustada, de enero de 1985 a octubre de 2026. Es la referencia que el trabajo intenta superar. Objetivo 1. Origen: OECD Data Explorer, conjunto «Composite leading indicators».
- **Eurostat.** IPC armonizado de automóviles de segunda mano en España (2015 = 100), de diciembre de 2015 a diciembre de 2025, último mes del conjunto de datos de Eurostat. Objetivos 2 y 3. Origen: [prc_hicp_midx](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_midx/default/table?lang=en).

El periodo exacto, el número de observaciones y la dirección de descarga de cada serie están en [`docs/catalogo_de_series.csv`](docs/catalogo_de_series.csv).

## Fuentes sectoriales incluidas

Los publican dos empresas del sector, no organismos oficiales, y ninguna ofrece un fichero de datos.

- **AUTO1 Group Price Index.** Índice mensual de precios mayoristas de vehículos usados en Europa (enero de 2015 = 100), de enero de 2015 a noviembre de 2026. La serie completa está en el código del gráfico de la [página del índice](https://www.auto1-group.com/index/) y el script la lee de ahí. Objetivos 2 y 3.
- **coches.net, precio medio de oferta del vehículo de ocasión.** Precio medio mensual en euros y variación interanual, de enero de 2023 a octubre de 2026, transcritos a mano de los gráficos de doce ediciones del informe [Mobility Trends](https://www.coches.net/blog-profesionales/cochesnet-mobility-trends/). El archivo guarda lo publicado en cada edición, porque coches.net ha recalculado la serie y un mismo mes cambia de valor de una edición a otra; el detalle está en el diccionario. Objetivos 2 y 3.
- **coches.net, cifras de los informes Mobility Trends.** Las cifras que cada informe da en su texto, edición a edición: ventas de turismos de ocasión según Ideauto (total, variaciones, acumulado y reparto por combustible y antigüedad), matriculaciones de turismos nuevos según la DGT (ediciones de 2025), variación de la oferta y la demanda en coches.net y precio medio de oferta, total y por combustible y antigüedad. 286 cifras de las doce ediciones, cada una con la frase literal del PDF de la que sale y su página. Sirven de contraste y no se usan para estimar modelos. Objetivos 1 a 3.

## Datos propios (muestra anonimizada)

Tres tablas en `datos/muestra/propios/`, enlazadas por un código de vehículo común (`id_vehiculo`). Ninguna lleva clientes, matrículas, bastidores ni números de factura; las plataformas de subastas y los vendedores van codificados, y la tabla que relaciona cada código con su origen no se publica. El detalle de cada variable está en el diccionario.

- **Subastas profesionales** (`subastas_lotes.csv`). Los 1.437 lotes publicados el 2 de diciembre de 2026 en cuatro plataformas profesionales de subastas de vehículos de ocasión (P1 a P4), con cierre entre el 3 y el 8 de diciembre: 1.093 coches distintos, porque una plataforma publica también lotes de las otras. Precio de salida, precio fijo o puja vigente en el momento de la captura, atributos del coche y, en una plataforma, daños declarados. Es la primera captura; las siguientes se añadirán con los mismos códigos. Objetivos 2 y 3.
- **Anuncios de Auto DMD Care** (`anuncios.csv`). 323 anuncios de 181 coches en coches.net (y Milanuncios), Autocasión y la web de la empresa, insertados de enero de 2024 a noviembre de 2026, con precio, atributos, visitas, contactos y estado el 2 de diciembre de 2026. Objetivos 2 y 3.
- **Ventas de Auto DMD Care** (`ventas.csv`). 133 ventas facturadas de enero de 2024 a noviembre de 2026, con mes, precio, régimen de IVA, tipo de cliente y, en 2026, canal de compra, canal de venta y días en stock. El precio de compra, los gastos y el margen no se publican. Objetivo 3.

## Pendiente de incorporar

- **Fuentes sectoriales de contraste** (Ganvam, Faconauto, Asociación Española de Renting de Vehículos y Fleet People). Se citan en la memoria y no se usan para estimar modelos.

## Formato de los archivos

- CSV en UTF-8, separados por comas, con punto decimal y una fila de cabecera.
- Series temporales en formato largo: una fila por serie y periodo, con `serie`, `fecha` (primer día del periodo, `AAAA-MM-DD`), `periodo` (`AAAA-MM` o `AAAA-Tn`) y `valor`.
- El archivo de coches.net tiene una fila por edición del informe y mes, con el precio y la variación interanual que publica esa edición.
- Los valores de las fuentes públicas no se transforman respecto del origen. En los microdatos de la DGT solo se quitan los espacios de relleno del formato de ancho fijo y se añade el número de línea del registro en el fichero original.
- El bastidor de los vehículos aparece como lo publica la DGT desde febrero de 2025: los diez primeros caracteres y el resto con asteriscos. En los ficheros anteriores venía completo y el script lo enmascara igual.
- Ningún dato se ha reconstruido ni estimado: todo lo que hay en `datos/muestra/` sale de un fichero descargado, identificado en `procedencia.csv` por su dirección, su fecha de descarga y su huella SHA-256. Los PDF de coches.net se identifican uno a uno en `datos/muestra/cochesnet/cochesnet_ediciones.csv`. Los datos propios salen de exportaciones y lecturas de paneles profesionales sin dirección pública: `procedencia.csv` anota su origen, la fecha y qué se ha eliminado o unificado.

## Cómo reproducir la descarga

Hace falta Python 3.9 o posterior. Los scripts solo usan la biblioteca estándar; `cochesnet_indicadores.py` necesita además `pdftotext` (Poppler) para leer el texto de los PDF.

```
python src/descarga/dgt_microdatos.py
python src/descarga/ine_series.py
python src/descarga/seguridad_social_afiliacion.py
python src/descarga/banco_de_espana_series.py
python src/descarga/ocde_cli.py
python src/descarga/eurostat_ipca.py
python src/descarga/auto1_indice.py
python src/descarga/cochesnet_mobility_trends.py
python src/descarga/cochesnet_indicadores.py
python src/generar_diccionario.py
```

Los ficheros originales se guardan en `datos/bruto/`, que no se versiona. Para muestrear otros meses de la DGT basta con indicarlos: `python src/descarga/dgt_microdatos.py 202501 202502`. Los organismos revisan sus series, así que una descarga posterior puede dar valores distintos de los que hay aquí; la fecha de cada descarga está en `procedencia.csv`.

## Condiciones de uso de los datos

Los datos pertenecen a los organismos que los publican. Cada uno fija sus condiciones de reutilización en su aviso legal y aquí se cita siempre la fuente: [INE](https://www.ine.es/aviso_legal), [Eurostat](https://ec.europa.eu/eurostat/web/main/help/copyright-notice), [Banco de España](https://www.bde.es/wbe/es/pie/aviso-legal/), [Seguridad Social](https://www.seg-social.es/wps/portal/wss/internet/AvisoLegal), DGT y OCDE. El índice de AUTO1 Group y las cifras de coches.net pertenecen a esas empresas, que los publican en abierto; aquí se reproducen citando la fuente. Los datos propios se publican anonimizados y solo como muestra de este trabajo.

## Uso de inteligencia artificial

El uso de herramientas de inteligencia artificial en el trabajo se documenta, según la taxonomía CRediT, en un registro que se entrega con la memoria final.
