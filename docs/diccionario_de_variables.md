# Diccionario de variables

Describe cada archivo de `datos/muestra/` y sus variables. La versión para tratar con un programa es [`diccionario_de_variables.csv`](diccionario_de_variables.csv), con una fila por variable; las series temporales se describen una a una en [`catalogo_de_series.csv`](catalogo_de_series.csv). Este documento se genera con `src/generar_diccionario.py`.

Los valores no se transforman respecto del origen. Las fechas de las series se escriben como `AAAA-MM-DD` (primer día del periodo). En los microdatos de la DGT se conservan como vienen (`DDMMAAAA`).

## DGT: microdatos de transferencias y matriculaciones

Archivos: `datos/muestra/dgt/transferencias_201412_muestra.csv`, `transferencias_202610_muestra.csv`, `matriculaciones_201412_muestra.csv` y `matriculaciones_202610_muestra.csv`.

Cada archivo es una muestra aleatoria de 1.000 registros del fichero mensual de la DGT. Un registro es un trámite sobre un vehículo: un cambio de titularidad (transferencias) o una matriculación. Los dos ficheros comparten el mismo diseño de registro, de 69 campos y 714 caracteres, que es el del documento oficial «Interfaz de envío de datos» (versión de febrero de 2026). El diseño completo, con posiciones y longitudes, está en [`dgt_microdatos_campos.csv`](dgt_microdatos_campos.csv) y los códigos, en [`dgt_tablas_de_codigos.csv`](dgt_tablas_de_codigos.csv).

- `transferencias_201412_muestra.csv`: mes 2014-12; 1.000 registros elegidos al azar entre 336.684 (semilla 20261201).
- `transferencias_202610_muestra.csv`: mes 2026-10; 1.000 registros elegidos al azar entre 395.903 (semilla 20261201).
- `matriculaciones_201412_muestra.csv`: mes 2014-12; 1.000 registros elegidos al azar entre 99.888 (semilla 20261201).
- `matriculaciones_202610_muestra.csv`: mes 2026-10; 1.000 registros elegidos al azar entre 177.323 (semilla 20261201).

Variables (nombre en el archivo; entre paréntesis, longitud en origen):

- `NUM_LINEA_ORIGEN`: número de línea del registro en el fichero original. Lo añade el script para que cada registro de la muestra pueda localizarse en el origen.
- `FEC_MATRICULA` (8): Fecha de matriculación del vehículo. Formato: DATE, DDMMYYYY.
- `COD_CLASE_MAT` (1): Código de clase de matrícula. Códigos: tabla `COD_CLASE_MAT` (9 valores).
- `FEC_TRAMITACION` (8): Fecha de tramitación, que se corresponde con la fecha de transferencia del vehículo contenida en los datos de transferencias. Formato: DATE, DDMMYYYY. Nota: En las muestras está informada en todas las transferencias y solo en unas pocas matriculaciones.
- `MARCA_ITV` (30): Descripción de la marca del vehículo.
- `MODELO_ITV` (22): Modelo del vehículo.
- `COD_PROCEDENCIA_ITV` (1): Código de la procedencia del vehículo. Códigos: tabla `COD_PROCEDENCIA` (5 valores).
- `BASTIDOR_ITV` (21): Ocho primeros caracteres del Bastidor del vehículo. El resto se completa con *. Nota: En los ficheros de 2026 se ven diez caracteres y once asteriscos, no ocho como dice el diseño. En los de 2014 el bastidor venía completo: el script lo deja igual que en 2026.
- `COD_TIPO` (2): Código del tipo de vehículo. Códigos: tabla `COD_TIPO` (116 valores).
- `COD_PROPULSION_ITV` (1): Código del tipo de propulsión. Códigos: tabla `COD_PROPULSION` (13 valores).
- `CILINDRADA_ITV` (5): Cilindrada del vehículo. Formato: DECIMAL(5,0), FORMAT 'ZZZZ9'.
- `POTENCIA_ITV` (6): Potencia fiscal del vehículo. En CVF. Redondeado a la segunda cifra decimal. 3 enteros y 2 decimales EEEDD. Formato: DECIMAL (5,2), FORMAT 'ZZ9.99'.
- `TARA` (6): Tara del vehículo (peso del vehículo). La carga útil será el peso_max - tara. Formato: DECIMAL(7,0), FORMAT 'ZZZZ9'.
- `PESO_MAX` (6): Peso máximo del vehículo. Formato: DECIMAL(7,0), FORMAT 'ZZZZZ9'.
- `NUM_PLAZAS` (3): Número de plazas de un vehículo. Para un vehículo de carga, este campo indicará el número de plazas máximo permitido cuando el vehículo está "descargado". Formato: INTEGER, FORMAT 'ZZ9'.
- `IND_PRECINTO` (2): Indicador de vehículo precintado. Formato: Valores: SI / BLANCO.
- `IND_EMBARGO` (2): Indicador de vehículo embargado. Formato: Valores: SI / BLANCO.
- `NUM_TRANSMISIONES` (2): Número de transmisiones que ha tenido el vehículo. Formato: INTEGER, FORMAT '99'.
- `NUM_TITULARES` (2): Número de titulares del vehículo. Formato: INTEGER, FORMAT '99'.
- `LOCALIDAD_VEHICULO` (24): Localidad del domicilio del vehículo. Nota: Solo está informada en parte de los registros; el municipio figura siempre en MUNICIPIO y COD_MUNICIPIO_INE_VEH.
- `COD_PROVINCIA_VEH` (2): Código de la provincia donde está domiciliado el vehículo. Códigos: tabla `COD_PROVINCIA_VEH` (54 valores).
- `COD_PROVINCIA_MAT` (2): Código de la provincia donde fue matriculado el vehículo. Códigos: tabla `COD_PROVINCIA_MAT` (55 valores).
- `CLAVE_TRAMITE` (1): Código del trámite. Códigos: tabla `CLAVE_TRAMITE` (11 valores).
- `FEC_TRAMITE` (8): Fecha en la que se realizó el trámite.
- `CODIGO_POSTAL` (5): Código postal donde está domiciliado el vehículo. Formato: INTEGER, FORMAT '99999'.
- `FEC_PRIM_MATRICULACION` (8): Fecha de la primera matriculación del vehículo. Formato: DATE, DDMMYYYY. Nota: Informada en una parte pequeña de los registros de las muestras (entre 37 y 102 de cada 1.000).
- `IND_NUEVO_USADO` (1): Indica si el vehículo es nuevo (N) o usado (U) al momento de la matriculación FEC_MATRICULA. Este campo se calcula en el almacén de datos.
- `PERSONA_FISICA_JURIDICA` (1): Si es una persona física o jurídica el titular del vehículo. Formato: Valores: D (Física)/ X (Jurídica).
- `CODIGO_ITV` (9): Código ITV.
- `SERVICIO` (3): Código de servicio del vehículo (nueva versión del campo). Códigos: tabla `SERVICIO` (26 valores).
- `COD_MUNICIPIO_INE_VEH` (5): Código INE del municipio del domicilio del vehículo. Formato: INTEGER , FORMAT '99999'.
- `MUNICIPIO` (30): Nombre del municipio donde esta domiciliado el vehículo.
- `KW_ITV` (7): Potencia neta máxima en KW. Formato: DECIMAL(8,2), FORMAT 'ZZZ9.99'. Si es nulo el valor será '*******'.
- `NUM_PLAZAS_MAX` (3): Número de plazas máximo de un vehículo. Ejemplo 1: para un vehículo de carga, este campo indicará el número de plazas máximo permitido cuando el vehículo está "cargado". Formato: INTEGER , FORMAT 'ZZ9'.
- `CO2_ITV` (5): Emisiones CO2. Formato: SMALLINT, FORMAT 'ZZZZZ'.
- `RENTING` (1): Indica si es vehículo de renting. Formato: S (vehículo destinado a renting) N ó blanco (vehículo no destinado a renting). Nota: En las muestras, S aparece en 87 (2014-12) y 172 (2026-10) de cada 1.000 matriculaciones y en 0 y 1 de cada 1.000 transferencias.
- `COD_TUTELA` (1): Indica si un vehículo está a nombre de un titular menor de edad o con tutela judicial. Formato: N- No S - Si Blanco – sin especificar.
- `COD_POSESION` (1): Código del tipo de posesión del vehículo. Indica si es un vehículo con posesión por alguien distinto al titular (herencias, compraventas...). Formato: V- Venta S - Subasta Blanco – sin especificar.
- `IND_BAJA_DEF` (1): Indicador de baja definitiva del vehículo. Códigos: tabla `IND_BAJA_DEF` (12 valores).
- `IND_BAJA_TEMP` (1): Indicador de baja temporal del vehículo. Formato: S - el vehículo está dado de baja temporal N o blanco , el vehículo no está de baja temporal.
- `IND_SUSTRACCION` (1): Indicador de vehículo robado. Formato: S – el vehículo está denunciado como robado N o blanco el vehículo no esta denunciado como robado.
- `BAJA_TELEMATICA` (11): Si es una baja telemática su valor será “En desguace”. En caso contrario vendrá a blancos.
- `TIPO_ITV` (25): Tipo del vehículo.
- `VARIANTE_ITV` (25): Variante del vehículo.
- `VERSION_ITV` (35): Versión del vehículo.
- `FABRICANTE_ITV` (70): Fabricante del vehículo completo o completado.
- `MASA_ORDEN_MARCHA_ITV` (6): Masa en orden de marcha.
- `MASA_MAXIMA_TECNICA_ADMISIBLE_ITV` (6): Masa máxima técnicamente admisible. Nombre oficial: `MASA_MÁXIMA_TECNICA_ADMISIBLE_ITV`.
- `CATEGORIA_HOMOLOGACION_EUROPEA_ITV` (4): Categoría homologación UE. Nombre oficial: `CATEGORÍA_HOMOLOGACIÓN_EUROPEA_ITV`.
- `CARROCERIA` (4): Carrocería del vehículo.
- `PLAZAS_PIE` (3): Número plazas de pié. Formato: FORMAT 'zz9'.
- `NIVEL_EMISIONES_EURO_ITV` (8): Nivel emisiones EURO.
- `CONSUMO_WH_KM_ITV` (4): Consumo energía eléctrica. Formato: FORMAT 'zz9'. Nombre oficial: `CONSUMO WH/KM_ITV`.
- `CLASIFICACION_REGLAMENTO_VEHICULOS_ITV` (4): Clasificación Anexo II RD 2822. Nombre oficial: `CLASIFICACIÓN_REGLAMENTO_VEHICULOS_ITV`.
- `CATEGORIA_VEHICULO_ELECTRICO` (4): Categoría de vehículo eléctrico. Códigos: tabla `CATEGORÍA_VEHÍCULO_ELÉCTRICO` (4 valores). Nombre oficial: `CATEGORÍA_VEHÍCULO_ELÉCTRICO`.
- `AUTONOMIA_VEHICULO_ELECTRICO` (6): Autonomía del vehículo eléctrico. Nombre oficial: `AUTONOMÍA_VEHÍCULO_ELÉCTRICO`.
- `MARCA_VEHICULO_BASE` (30): Marca del vehículo base. Nombre oficial: `MARCA_VEHÍCULO_BASE`.
- `FABRICANTE_VEHICULO_BASE` (50): Fabricante del vehículo base. Nombre oficial: `FABRICANTE_VEHÍCULO_BASE`.
- `TIPO_VEHICULO_BASE` (35): Tipo del vehículo base. Nombre oficial: `TIPO_VEHÍCULO_BASE`.
- `VARIANTE_VEHICULO_BASE` (25): Variante del vehículo base. Nombre oficial: `VARIANTE_VEHÍCULO_BASE`.
- `VERSION_VEHICULO_BASE` (35): Versión del vehículo base. Nombre oficial: `VERSIÓN_VEHÍCULO_BASE`.
- `DISTANCIA_EJES_12_ITV` (4): Distancia entre ejes 1-2. Formato: FORMAT 'zz9'.
- `VIA_ANTERIOR_ITV` (4): En mm.
- `VIA_POSTERIOR_ITV` (4): En mm.
- `TIPO_ALIMENTACION_ITV` (1): M= monocombustible. B= bicombustible F= flexicombustiblel.
- `CONTRASENA_HOMOLOGACION_ITV` (25): Contraseña de homologación. Nombre oficial: `CONTRASEÑA_HOMOLOGACION_ITV`.
- `ECO_INNOVACION_ITV` (1): S= SI, N= NO. A la espera de definir por UE, hasta entonces se deja en blanco.
- `REDUCCION_ECO_ITV` (4): A la espera de definir por UE, hasta entonces se deba en blanco.
- `CODIGO_ECO_ITV` (25): A la espera de definir por UE, hasta entonces se deba en blanco.
- `FEC_PROCESO` (8): Fecha en la que grabo el proceso de la operación (matriculación, baja o transferencia). Formato: DATE, DDMMYYYY.

Códigos más usados en el trabajo:

- Propulsión (`COD_PROPULSION_ITV`): 0 = Gasolina; 1 = Diesel; 2 = Eléctrico; 3 = Otros; 4 = Butano; 5 = Solar; 6 = Gas Licuado de Petróleo; 7 = Gas Natural Comprimido; 8 = Gas Natural Licuado; 9 = Hidrógeno; A = Biometano; B = Etanol; C = Biodiesel.
- Trámite (`CLAVE_TRAMITE`): 1 = Matriculación ordinaria y de ciclomotores; 2 = Transferencia; 3 = Baja definitiva (excluidos Plan Renove, Baja por exportación y Tránsito comunitario); 4 = Baja definitiva por Plan Renove; 5 = Rematriculación; 6 = Baja temporal; 7 = Baja definitiva por Exportación y por Tránsito comunitario; 8 = Matriculación vehículo especial; 9 = Matriculación temporal; A = Prorroga matricula temporal; B = Paso de matrícula temporal a definitiva.
- Categoría de vehículo eléctrico: PHEV = Eléctrico Enchufable; REEV = Eléctrico de Autonomía Extendida; HEV = Eléctrico Híbrido; BEV = Eléctrico de Batería.
- Tipo de vehículo (`COD_TIPO`): 40 = turismo; los 116 códigos están en la tabla.
- Titular (`PERSONA_FISICA_JURIDICA`): D = persona física; X = persona jurídica.
- Renting (`RENTING`): S = vehículo destinado a renting; N o en blanco = no destinado a renting.

## INE: contabilidad trimestral, IPC, coste salarial y precio de la vivienda

Archivo: `datos/muestra/ine/ine_series.csv`.
854 filas. Series completas en formato largo.

Variables:

- `serie` (texto): Código de la serie en el organismo de origen; su descripción está en docs/catalogo_de_series.csv.
- `fecha` (fecha): Primer día del periodo al que se refiere el dato. Formato o unidad: AAAA-MM-DD.
- `periodo` (texto): Periodo de referencia. Formato o unidad: AAAA-MM (mensual) o AAAA-Tn (trimestral).
- `valor` (numérico): Valor de la serie tal como lo publica el origen. Formato o unidad: la de la serie (véase el catálogo).
- `tipo_dato` (texto): Estado del dato según el INE. Valores: Definitivo, Provisional.

Series:

- `CNTR6652`: Total Nacional. Datos ajustados de estacionalidad y calendario. Producto interior bruto a precios de mercado. Dato base. Índices de volumen encadenados. Unidad: Índice, 2020 = 100. Trimestral, de 1995-T1 a 2026-T3 (127 observaciones). Origen: INE. Contabilidad Nacional Trimestral de España, tabla 67824.
- `CNTR7161`: Total Nacional. Datos ajustados de estacionalidad y calendario. Gasto en consumo final de los hogares. Dato base. Índices de volumen encadenados. Unidad: Índice, 2020 = 100. Trimestral, de 1995-T1 a 2026-T3 (127 observaciones). Origen: INE. Contabilidad Nacional Trimestral de España, tabla 67824.
- `ETCL14396`: Industria, construcción y servicios (excepto actividades de los hogares como empleadores y de organizaciones y organismos extraterritoriales). Coste salarial total por trabajador. Euros. Total Nacional. Principales series de ETCL. Unidad: Euros. Trimestral, de 2000-T1 a 2026-T2 (106 observaciones). Origen: INE. Encuesta Trimestral de Coste Laboral, tabla 59391.
- `IPC290751`: Nacional. Índice general. Índice. Unidad: Índice, 2025 = 100. Mensual, de 2002-01 a 2026-10 (298 observaciones). Origen: INE. Índice de Precios de Consumo, tabla 76125.
- `IPC291515`: Nacional. Automóviles de segunda mano. Índice. Unidad: Índice, 2025 = 100. Mensual, de 2017-01 a 2026-10 (118 observaciones). Origen: INE. Índice de Precios de Consumo, tabla 76128 (subclase 07.1.1.2).
- `IPV1209`: Nacional. General. Índice. Unidad: Índice, 2025 = 100. Trimestral, de 2007-T1 a 2026-T2 (78 observaciones). Origen: INE. Índice de Precios de la Vivienda, tabla 80270.

## Seguridad Social: afiliación media por provincia

Archivo: `datos/muestra/seguridad_social/afiliacion_media_provincias.csv`.
9434 filas. Total de regímenes y de sexos.

Variables:

- `fecha` (fecha): Primer día del periodo al que se refiere el dato. Formato o unidad: AAAA-MM-DD.
- `periodo` (texto): Mes de referencia. Formato o unidad: AAAA-MM.
- `cod_provincia` (texto): Código de provincia de la Seguridad Social (coincide con el del INE); 00 es el total nacional. Formato o unidad: dos dígitos. Valores: 00 a 52.
- `provincia` (texto): Nombre de la provincia.
- `afiliados_medios` (numérico): Media mensual de afiliados en alta laboral, todos los regímenes y ambos sexos. Formato o unidad: personas.

## Banco de España: crédito al consumo y su tipo de interés

Archivo: `datos/muestra/banco_de_espana/bde_series.csv`.
667 filas. Series completas en formato largo.

Variables:

- `serie` (texto): Código de la serie en el organismo de origen; su descripción está en docs/catalogo_de_series.csv.
- `fecha` (fecha): Primer día del periodo al que se refiere el dato. Formato o unidad: AAAA-MM-DD.
- `periodo` (texto): Mes de referencia. Formato o unidad: AAAA-MM.
- `valor` (numérico): Valor de la serie tal como lo publica el origen. Formato o unidad: la de la serie (véase el catálogo).

Series:

- `DCF_M.N.ES.W0.S1M.S1.N.L.LE.F4A.T._Z.XDC._T.M.V.N._T`: Indicadores de liquidez y financiación. SEC 2010. Financiación. Hogares e ISFLSH. Préstamos de entidades de crédito para consumo. Saldo. Unidad: Miles de euros. Mensual, de 1994-12 a 2026-09 (382 observaciones). Origen: Banco de España. Boletín Estadístico, BE_3_21.7.
- `DN_1TI2T0007`: Tipos de interés. Nuevas operaciones. Entidades de crédito y EFC. TEDR. Hogares e ISFLSH. Crédito al consumo. Tipo medio ponderado. Unidad: Porcentaje. Mensual, de 2003-01 a 2026-09 (285 observaciones). Origen: Banco de España. Boletín Estadístico, BE_19_4.8.

## OCDE: indicador adelantado compuesto de España

Archivo: `datos/muestra/ocde/ocde_cli_espana.csv`.
502 filas. Serie completa en formato largo.

Variables:

- `serie` (texto): Código de la serie en el organismo de origen; su descripción está en docs/catalogo_de_series.csv.
- `fecha` (fecha): Primer día del periodo al que se refiere el dato. Formato o unidad: AAAA-MM-DD.
- `periodo` (texto): Mes de referencia. Formato o unidad: AAAA-MM.
- `valor` (numérico): Valor de la serie tal como lo publica el origen. Formato o unidad: la de la serie (véase el catálogo).

Series:

- `DF_CLI.ESP.M.LI.AA.H`: Composite leading indicator (CLI). Spain. Amplitude adjusted. OECD harmonised. Unidad: Index. Mensual, de 1985-01 a 2026-10 (502 observaciones). Origen: OCDE. Composite leading indicators [DSD_STES@DF_CLI].

## Eurostat: IPC armonizado de automóviles de segunda mano

Archivo: `datos/muestra/eurostat/eurostat_ipca_coches_segunda_mano.csv`.
121 filas. Serie completa en formato largo.

Variables:

- `serie` (texto): Código de la serie en el organismo de origen; su descripción está en docs/catalogo_de_series.csv.
- `fecha` (fecha): Primer día del periodo al que se refiere el dato. Formato o unidad: AAAA-MM-DD.
- `periodo` (texto): Mes de referencia. Formato o unidad: AAAA-MM.
- `valor` (numérico): Valor de la serie tal como lo publica el origen. Formato o unidad: la de la serie (véase el catálogo).

Series:

- `prc_hicp_midx.M.I15.CP07112.ES`: IPC armonizado. Second-hand motor cars. España. Unidad: Index, 2015=100. Mensual, de 2015-12 a 2025-12 (121 observaciones). Origen: Eurostat. HICP - monthly data (index) (1996-2025) [prc_hicp_midx].

## AUTO1 Group: índice de precios mayoristas de vehículos usados en Europa

Archivo: `datos/muestra/auto1/auto1_indice_precios.csv`.
143 filas. Serie completa en formato largo.

AUTO1 Group no publica un fichero de datos: la serie completa está escrita en el código del gráfico de la página del índice y el script la lee de ahí. Es un índice de precios mayoristas, calculado con las transacciones de la propia empresa en Europa, no solo en España.

Variables:

- `serie` (texto): Identificador de la serie. AUTO1 Group no le asigna código: se usa AUTO1_GROUP_PRICE_INDEX.
- `fecha` (fecha): Primer día del periodo al que se refiere el dato. Formato o unidad: AAAA-MM-DD.
- `periodo` (texto): Mes de referencia. Formato o unidad: AAAA-MM.
- `valor` (numérico): Valor de la serie tal como lo publica el origen. Formato o unidad: la de la serie (véase el catálogo).

Series:

- `AUTO1_GROUP_PRICE_INDEX`: AUTO1 Group Price Index. Precios mayoristas de vehículos usados en Europa, a partir de las transacciones de AUTO1 Group. Unidad: Índice, enero de 2015 = 100. Mensual, de 2015-01 a 2026-11 (143 observaciones). Origen: AUTO1 Group. AUTO1 Group Price Index (serie del gráfico de la página del índice).

## coches.net: precio medio de oferta del vehículo de ocasión

Archivo: `datos/muestra/cochesnet/cochesnet_precio_medio_oferta.csv`.
169 filas. Transcripción manual de los rótulos del gráfico de precio medio de cada edición, una fila por edición y mes.

Cada informe mensual trae un gráfico con el precio medio de oferta de los últimos meses (trece, por lo general) y su variación interanual. Las cifras están rotuladas dentro de una imagen, así que se han transcrito a mano de los PDF, edición por edición. El script comprueba que cada edición trae meses consecutivos y que la variación publicada coincide con la que resulta de los precios cuando el informe da los dos meses.

El archivo conserva lo publicado en cada edición y no elige un valor por mes, porque coches.net ha recalculado la serie. La edición con datos de febrero de 2026 da para los mismos meses precios entre un 0,3 % y un 1,2 % más altos que las anteriores y variaciones interanuales distintas (octubre de 2025: +5,28 % antes y +4,0 % después). Las ediciones hasta la de enero de 2026 cubren de enero de 2023 a enero de 2026 con diferencias de 1 a 3 euros entre ellas; las posteriores, de febrero de 2025 a octubre de 2026. Cómo se empalman los dos tramos se decidirá en la ingeniería del dato.

Antes de la edición con datos de enero de 2025 el informe calculaba el precio medio de otra manera, con valores en torno a 20.500 euros. Las ediciones 2025-02 y 2025-03 (portadas de marzo y abril de 2025) avisan del cambio de metodología. Esos valores no son comparables y no se incluyen.

Variables:

- `edicion` (texto): Edición del informe de la que sale la fila, identificada por su último mes con dato; su portada, la dirección del PDF y su huella están en cochesnet_ediciones.csv. Formato o unidad: AAAA-MM.
- `periodo` (texto): Mes al que se refiere el precio. Formato o unidad: AAAA-MM.
- `fecha` (fecha): Primer día del periodo al que se refiere el dato. Formato o unidad: AAAA-MM-DD.
- `precio_medio_eur` (numérico): Precio medio de oferta de los vehículos de ocasión anunciados en coches.net ese mes, según esa edición. Formato o unidad: euros.
- `variacion_interanual_pct` (numérico): Variación del precio medio respecto al mismo mes del año anterior, tal como la publica esa edición y con sus mismos decimales; vacío si la edición no la da para ese mes. Formato o unidad: porcentaje.

## coches.net: ediciones del informe Mobility Trends usadas

Archivo: `datos/muestra/cochesnet/cochesnet_ediciones.csv`.
12 filas. Lista de las ediciones usadas, con la dirección y la huella SHA-256 de cada PDF.

Variables:

- `edicion` (texto): Último mes con dato de la edición. Formato o unidad: AAAA-MM.
- `portada` (texto): Título de la portada del informe. Las ediciones publicadas hasta diciembre de 2025 llevan el mes de publicación; las publicadas desde febrero de 2026, el mes de los datos.
- `fecha_pdf` (fecha): Fecha de creación que figura en el propio PDF. Formato o unidad: AAAA-MM-DD.
- `url` (texto): Dirección del PDF.
- `sha256` (texto): Huella SHA-256 del PDF descargado.
- `paginas_grafico` (texto): Página o páginas del PDF donde está el gráfico transcrito.
- `primer_mes` (texto): Primer mes transcrito de la edición. Formato o unidad: AAAA-MM.
- `ultimo_mes` (texto): Último mes transcrito de la edición. Formato o unidad: AAAA-MM.
- `meses` (numérico): Número de meses transcritos de la edición.

## Procedencia de cada archivo

Archivo: `datos/muestra/procedencia.csv`.

Variables:

- `archivo` (texto): Archivo de datos/muestra al que se refiere la fila.
- `fuente` (texto): Organismo y conjunto de datos de origen.
- `url_origen` (texto): Dirección exacta de la que se descargó el fichero original.
- `fecha_descarga_utc` (fecha y hora): Momento de la descarga del fichero original. Formato o unidad: AAAA-MM-DDThh:mm:ssZ.
- `sha256_origen` (texto): Huella SHA-256 del fichero original descargado.
- `filas` (numérico): Filas de datos del archivo, sin la cabecera.
- `periodo` (texto): Periodo que cubre el archivo.
- `transformacion` (texto): Qué se ha hecho con el fichero original para obtener el archivo.

## Catálogo de series

Archivo: `docs/catalogo_de_series.csv`.

Variables:

- `archivo` (texto): Archivo de datos/muestra que contiene la serie.
- `serie` (texto): Código de la serie en el organismo de origen.
- `descripcion` (texto): Descripción de la serie según el origen.
- `unidad` (texto): Unidad de medida según el origen.
- `frecuencia` (texto): Frecuencia de la serie. Valores: mensual, trimestral.
- `primera_observacion` (texto): Primer periodo con dato.
- `ultima_observacion` (texto): Último periodo con dato.
- `observaciones` (numérico): Número de periodos con dato.
- `origen` (texto): Organismo, estadística y tabla de origen.
- `url_origen` (texto): Dirección de descarga de la serie.

## Datos propios (pendientes de incorporar)

El trabajo usa además tres conjuntos de datos propios. Todavía no están en el repositorio; se añadirán su diccionario y, según el caso, su muestra, cuando esté decidido el método de anonimización.

- Captura diaria de subastas profesionales: precio de salida, equipamiento y daños declarados de cada lote.
- Captura de anuncios minoristas: precio, atributos y días en venta.
- Operaciones de Auto DMD Care: precios de compra y de venta, gastos y fechas, sin clientes, matrículas ni bastidores.
