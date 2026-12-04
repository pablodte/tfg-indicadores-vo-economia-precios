# Diccionario de variables

Describe cada archivo de `datos/muestra/` y sus variables. La versión para tratar con un programa es [`diccionario_de_variables.csv`](diccionario_de_variables.csv), con una fila por variable; las series temporales se describen una a una en [`catalogo_de_series.csv`](catalogo_de_series.csv). Este documento se genera con `src/generar_diccionario.py`.

Los valores no se transforman respecto del origen, salvo en los datos propios, que se anonimizan y unifican como se explica en su apartado. Las fechas de las series se escriben como `AAAA-MM-DD` (primer día del periodo). En los microdatos de la DGT se conservan como vienen (`DDMMAAAA`).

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

## coches.net: cifras de los informes Mobility Trends por edición

Archivo: `datos/muestra/cochesnet/cochesnet_indicadores.csv`.
286 filas. Cifras leídas a mano del texto de cada edición (no de los gráficos), una fila por edición, periodo e indicador, con la frase literal y la página.

Además del gráfico de precio, cada informe Mobility Trends da en su texto las cifras del mes: ventas de turismos de ocasión según Ideauto (total, variación, acumulado del año y reparto por combustible y antigüedad), matriculaciones de turismos nuevos según la DGT (solo en las ediciones de 2025), la variación de la oferta y de la demanda en coches.net y el precio medio de oferta, total y por combustible y antigüedad. El archivo recoge esas cifras con una fila por edición, periodo e indicador, para compararlas de un mes a otro y de una edición a otra. No todas las ediciones dan las mismas: el número de ediciones de cada indicador va de 1 a 12.

Solo se recogen cifras escritas en el texto, no las que hay que leer en un gráfico, ni las que el informe da de forma aproximada («casi el 12%»). Cada fila lleva la frase literal y la página, y el script comprueba que la frase está en esa página del PDF. coches.net no siempre dice la base de las variaciones de oferta y demanda: en la edición de febrero de 2025 la demanda es mensual y desde la de marzo de 2025, cuando la indica, interanual. Las cifras de meses pasados permiten ver revisiones: las ventas de octubre de 2025 son 223.416 en su edición y 227.076 en la de octubre de 2026. Quedan fuera las encuestas de cada mes, que no se repiten, y los gráficos de oferta y demanda por combustible y antigüedad, que no llevan cifras.

Variables:

- `edicion` (texto): Edición del informe: último mes con dato, como en cochesnet_ediciones.csv. Formato o unidad: AAAA-MM.
- `periodo` (texto): Mes o año al que se refiere el valor. Puede ser anterior a la edición cuando el informe da una cifra de un mes pasado; así se ven las revisiones de una edición a otra. Formato o unidad: AAAA-MM o AAAA.
- `bloque` (texto): Apartado del informe. Valores: vehículo nuevo, vehículo de ocasión, oferta y demanda en coches.net, precio de oferta.
- `indicador` (texto): Código del indicador (61 distintos); su significado va en la columna descripcion.
- `descripcion` (texto): Qué mide el indicador.
- `comparacion` (texto): Base de la variación, tal como la indica el informe; vacío en los niveles. «no indicada» cuando el texto no la dice. Valores: interanual, mensual, frente al trimestre anterior, no indicada.
- `valor` (numérico): Valor publicado, sin transformar.
- `unidad` (texto): Unidad del valor. Valores: unidades, %, euros.
- `fuente_dato` (texto): Origen del dato según el informe. Valores: DGT, Ideauto, coches.net, coches.net (barómetro).
- `pagina` (numérico): Página del PDF de la edición.
- `cita` (texto): Frase literal del PDF de la que sale el valor.
- `nota` (texto): Aclaraciones: redondeos del texto, cifras que el informe da como «más de», categorías distintas.

## Datos propios: lotes de subastas profesionales

Archivo: `datos/muestra/propios/subastas_lotes.csv`.
1437 filas. Unión de 7 exportaciones (otras 5 eran copias idénticas y se descartaron).

Captura propia del 2 de diciembre de 2026: los lotes publicados ese día en cuatro plataformas profesionales de subastas de vehículos de ocasión a las que tiene acceso Auto DMD Care, con cierre entre el 3 y el 8 de diciembre. Son 1.437 lotes y 1.093 coches distintos: una de las plataformas (P2) publica también lotes de las otras tres, así que 344 coches aparecen dos veces (84 de P1, los 80 de P3 y 180 de P4). El mismo coche se reconoce por la matrícula o el bastidor cuando las dos plataformas los exportan y, si no, por marca, kilómetros y mes de matriculación. Los coches de P1 que vende V2 aparecen en P2 con un precio 200 euros más alto en 77 de 84 casos, y los de P4, con una puja 400 euros por encima del precio de salida en 165 de 180.

Las plataformas y los vendedores van codificados (P1 a P4 y V1 a V3) y la matrícula, el bastidor, el número de catálogo y el enlace al lote se eliminan; la tabla que relaciona cada código con su origen es privada. Cada plataforma exporta campos distintos: la descripción de cada variable dice cuáles la traen. No se observa el precio final de adjudicación, sino el precio de salida, el precio fijo o la puja vigente en el momento de la captura, ni el equipamiento, que ninguna plataforma exporta.

Variables:

- `id_lote` (texto): Código del lote. Un mismo lote conserva su código en capturas posteriores. No guarda relación con la matrícula ni con el bastidor. Formato o unidad: L y seis cifras.
- `id_vehiculo` (texto): Código del coche. Es el mismo en todas las plataformas en que se publica y en las tablas de anuncios y ventas. Formato o unidad: C y seis cifras.
- `fecha_captura` (fecha): Día de la descarga. Formato o unidad: AAAA-MM-DD.
- `plataforma` (texto): Plataforma de subastas, codificada. Valores: P1, P2, P3, P4.
- `vendedor` (texto): Entidad que vende el lote (sociedad de renting o entidad financiera), codificada. Cuando la plataforma no lo indica se toma de la publicación del mismo coche en otra plataforma. Valores: V1, V2, V3, otro o sin identificar.
- `canal` (texto): Canal de venta dentro de la plataforma, tal como lo nombra (solo P2). Valores: renting.
- `modalidad` (texto): Tipo de venta, agrupado en categorías genéricas. Valores: subasta, subasta sin negociación, adjudicación en el día, subasta abierta, precio fijo.
- `cierre` (fecha y hora): Fecha y hora de cierre del lote. Vacío en P1 y P4, que no la exportan. P2 da el día de la semana: la fecha es el primer día con ese nombre a partir de la captura. Formato o unidad: AAAA-MM-DD hh:mm.
- `cierre_prorrogable` (texto): Si el cierre se alarga cuando entran pujas en los últimos minutos (solo P2). Valores: sí, no.
- `marca` (texto): Marca, en mayúsculas, sin tildes y con el mismo nombre en todas las fuentes.
- `modelo_version` (texto): Modelo y versión tal como los publica la plataforma. En P2 el texto incluye además combustible, potencia, puertas, cambio y color.
- `tipo_vehiculo` (texto): Tipo de vehículo según la plataforma; vacío en P1. Valores: turismo, comercial.
- `carroceria` (texto): Carrocería, agrupada en categorías comunes a todas las fuentes (P1 y P4). Valores: berlina, familiar, pequeño o compacto, SUV, 4x4 o pick-up, coupé, cabrio, monovolumen, comercial, otro.
- `combustible` (texto): Combustible (P2 y P4). En P2 se lee del texto de la versión y queda vacío cuando la plataforma pone «Desconocido». Valores: diésel, gasolina, híbrido, híbrido enchufable, eléctrico, GLP, gas natural, otro.
- `cambio` (texto): Tipo de cambio (P1, P2 y P4). Valores: manual, automático.
- `potencia_cv` (numérico): Potencia del motor (P2, cuando el texto la da en CV, y P4). Formato o unidad: CV.
- `fecha_matriculacion` (texto): Mes de la primera matriculación. Formato o unidad: AAAA-MM.
- `km` (numérico): Kilómetros declarados. Formato o unidad: km.
- `color` (texto): Color tal como lo publica la plataforma; en P2, unas veces en español y otras en inglés.
- `provincia` (texto): Provincia donde está el coche (P2 y P4; en P4 se deduce del nombre de la campa).
- `regimen_iva` (texto): Régimen de IVA del lote. Valores: IVA incluido, REBU.
- `precio_salida_eur` (numérico): Precio de salida (P4) o precio mínimo de la subasta (P1). Formato o unidad: euros.
- `precio_fijo_eur` (numérico): Precio de los lotes que se venden a precio fijo (P1). Formato o unidad: euros.
- `puja_vigente_eur` (numérico): Puja más alta en el momento de la captura (P2). Si nadie ha pujado, es el precio de salida. Cambia hasta el cierre. Formato o unidad: euros.
- `precio_incluye_gastos_gestion` (texto): Si el precio publicado incluye los gastos de gestión de la plataforma; vacío cuando la plataforma no lo indica. Valores: no.
- `valor_opciones_eur` (numérico): Precio total de las opciones del coche según la plataforma (P4). Formato o unidad: euros.
- `co2_g_km` (numérico): Emisiones de CO2 (P4). Formato o unidad: g/km.
- `danos_declarados` (texto): Daños del informe de peritación, separados por « ; », cada uno como pieza / daño / reparación, en inglés y tal como se publican (P3).
- `n_danos` (numérico): Número de daños declarados (P3).

## Datos propios: anuncios de Auto DMD Care

Archivo: `datos/muestra/propios/anuncios.csv`.
323 filas. Una fila por anuncio y portal.

Lectura en pantalla, en modo de solo lectura, de los anuncios de Auto DMD Care el 2 de diciembre de 2026: los 155 insertados desde enero de 2024 en el panel profesional de coches.net (quedan fuera 97 anteriores), los 71 de Autocasión y los 97 de la web de la empresa. Hay una fila por anuncio y portal, 323 en total, que corresponden a 181 coches: el mismo coche suele anunciarse en varios portales. La matrícula solo se usa para enlazar los anuncios del mismo coche entre sí y con las ventas, y se elimina; también la referencia del anuncio en cada portal. De los interesados solo se recogen los recuentos de contactos, nunca sus datos.

En siete anuncios de coches.net la ficha tiene desmarcado «Impuestos incluidos», así que su precio podría no incluir el IVA; se recoge tal cual.

Variables:

- `id_anuncio` (texto): Código del anuncio. Formato o unidad: A y cinco cifras.
- `id_vehiculo` (texto): Código del coche, el mismo que en las tablas de subastas y ventas. Formato o unidad: C y seis cifras.
- `enlace_vehiculo` (texto): Cómo se ha identificado el coche del anuncio: por la matrícula que da el portal, o por coincidir marca, kilómetros y precio con un único anuncio que sí la da. Vacío si no se ha podido enlazar: el anuncio cuenta como un coche aparte. Valores: matrícula, marca, km y precio.
- `portal` (texto): Dónde está publicado el anuncio. coches.net PRO es el panel profesional de coches.net, desde el que se publica también en Milanuncios. Valores: coches.net PRO, Autocasión, web propia.
- `publicado_cochesnet` (texto): Si el anuncio estaba publicado en coches.net el día de la extracción (solo coches.net PRO). Valores: sí, no.
- `publicado_milanuncios` (texto): Si el anuncio estaba publicado en Milanuncios el día de la extracción (solo coches.net PRO). Valores: sí, no.
- `estado` (texto): Estado del anuncio el día de la extracción. Los paneles de coches.net y Autocasión solo distinguen publicado y no publicado; la web distingue en venta, en preparación y vendido (incluye los reservados). Valores: publicado, no publicado, en venta, en preparación, vendido.
- `fecha_publicacion` (fecha): Alta del anuncio. Autocasión solo la muestra en los anuncios activos. Formato o unidad: AAAA-MM-DD.
- `fecha_baja` (fecha): Baja del anuncio (solo algunos de la web). Formato o unidad: AAAA-MM-DD.
- `precio_eur` (numérico): Precio al contado anunciado el día de la extracción. Formato o unidad: euros.
- `marca` (texto): Marca, con el mismo nombre en todas las fuentes.
- `modelo` (texto): Modelo tal como lo publica el portal.
- `version` (texto): Versión tal como la publica el portal (a veces recortada por el propio panel).
- `anio_matriculacion` (numérico): Año de la primera matriculación. Formato o unidad: AAAA.
- `mes_matriculacion` (numérico): Mes de la primera matriculación (solo Autocasión). Formato o unidad: MM.
- `km` (numérico): Kilómetros anunciados. Formato o unidad: km.
- `combustible` (texto): Combustible. Valores: diésel, gasolina, híbrido, híbrido enchufable, eléctrico, gas natural, otro.
- `cambio` (texto): Tipo de cambio. Valores: manual, automático.
- `potencia_cv` (numérico): Potencia del motor. Formato o unidad: CV.
- `carroceria` (texto): Carrocería, agrupada en las mismas categorías que las subastas.
- `puertas` (numérico): Número de puertas.
- `plazas` (numérico): Número de plazas.
- `etiqueta_dgt` (texto): Etiqueta medioambiental de la DGT. Valores: 0, ECO, C, B.
- `garantia_meses` (numérico): Garantía ofrecida. Formato o unidad: meses.
- `iva_deducible` (texto): Si el anuncio indica IVA deducible (Autocasión y web). Valores: sí, no.
- `n_fotos` (numérico): Número de fotos del anuncio.
- `visitas` (numérico): Visitas acumuladas por el anuncio desde su publicación; en coches.net PRO, suma de coches.net y Milanuncios.
- `contactos_total` (numérico): Contactos recibidos por el anuncio (llamadas, mensajes, WhatsApp y otros), acumulados.
- `contactos_telefono` (numérico): Llamadas recibidas (solo coches.net PRO).
- `contactos_mensaje` (numérico): Mensajes recibidos (solo coches.net PRO).
- `contactos_whatsapp` (numérico): Contactos por WhatsApp (solo coches.net PRO).
- `favoritos` (numérico): Veces que el anuncio se ha guardado como favorito.
- `destacado` (texto): Si el anuncio tenía activo un producto de visibilidad de pago el día de la extracción; en coches.net PRO solo se anota el sí. Valores: sí, no.
- `fecha_extraccion` (fecha): Día de la lectura del panel. Formato o unidad: AAAA-MM-DD.

## Datos propios: ventas de Auto DMD Care

Archivo: `datos/muestra/propios/ventas.csv`.
133 filas. Una fila por venta (si la factura se rectificó o se volvió a emitir, cuenta la última).

Ventas de vehículos de Auto DMD Care facturadas entre enero de 2024 y noviembre de 2026: 133 ventas (45 en 2024, 44 en 2025 y 44 en 2026), incluidas tres motos. Las de 2024 y 2025 salen del programa de contabilidad que la empresa usaba entonces (Odoo); las de 2026, de Holded, completadas con el panel de gestión de la empresa, que añade el canal de compra, el de venta y los días en stock. Una venta es una factura con una línea de coche. Cuando una factura se anula con una rectificativa o se vuelve a emitir, cuenta la última.

Se eliminan el cliente, la matrícula, el número de factura y el día. El precio de compra, los gastos y el margen de cada coche no se publican. Las facturas no traen los atributos del coche: el año, los kilómetros y el resto se toman de sus anuncios cuando el coche tiene alguno enlazado.

Variables:

- `id_venta` (texto): Código de la venta. Formato o unidad: S y cinco cifras.
- `id_vehiculo` (texto): Código del coche, el mismo que en las tablas de subastas y anuncios. Tres coches se vendieron dos veces y tienen dos filas. Formato o unidad: C y seis cifras.
- `fuente` (texto): De dónde sale la venta: el programa de contabilidad de 2024-2025, el de 2026 completado con el panel de gestión, o solo el panel cuando la factura no estaba en la descarga. Valores: Odoo, Holded y panel, panel.
- `mes_venta` (texto): Mes de la factura de venta. Formato o unidad: AAAA-MM.
- `marca` (texto): Marca, con el mismo nombre en todas las fuentes.
- `modelo_version` (texto): Modelo y versión tal como figuran en la factura, sin la matrícula.
- `anio_matriculacion` (numérico): Año de la primera matriculación, tomado de los anuncios del coche; vacío si no tiene anuncio enlazado. Formato o unidad: AAAA.
- `km` (numérico): Kilómetros anunciados, tomados de los anuncios del coche. Formato o unidad: km.
- `combustible` (texto): Combustible, tomado de los anuncios del coche.
- `cambio` (texto): Tipo de cambio, tomado de los anuncios del coche.
- `potencia_cv` (numérico): Potencia, tomada de los anuncios del coche. Formato o unidad: CV.
- `carroceria` (texto): Carrocería, tomada de los anuncios del coche.
- `fuente_atributos` (texto): Portales de los que salen los atributos anteriores.
- `precio_venta_total_eur` (numérico): Importe total de la factura de venta, impuestos incluidos. En REBU suma la línea del coche y la de costes y adecuaciones. Formato o unidad: euros.
- `base_imponible_eur` (numérico): Base imponible total de la factura, tal como la registra el programa de contabilidad. Formato o unidad: euros.
- `regimen_iva` (texto): Régimen de IVA de la venta. «sin IVA desglosado»: la factura no lleva impuesto ni línea de costes REBU. Valores: general, REBU, exenta (entrega intracomunitaria), sin IVA desglosado.
- `tipo_cliente` (texto): Tipo de comprador. Valores: particular, empresa.
- `canal_compra` (texto): De dónde compró el coche Auto DMD Care. V1 a V3 son los mismos vendedores codificados de las subastas. En 2024-2025 solo consta cuando la factura de compra lleva la matrícula. Valores: V1, V2, V3, particular, gestión de venta, subasta (otra plataforma), subasta (sin identificar), otro.
- `gestion_venta` (texto): Si el coche era de un cliente y la empresa lo vendió por él (2026). Valores: sí, no.
- `vehiculo_a_cuenta` (texto): «sí» si el panel anota que el comprador entregó otro coche como parte del pago (2026). Valores: sí.
- `dias_en_stock` (numérico): Días en stock según el panel de gestión (2026). Formato o unidad: días.
- `canal_venta` (texto): Por dónde llegó el comprador, según el panel de gestión (2026, solo parte de las ventas).

## Procedencia de cada archivo

Archivo: `datos/muestra/procedencia.csv`.

Variables:

- `archivo` (texto): Archivo de datos/muestra al que se refiere la fila.
- `fuente` (texto): Organismo y conjunto de datos de origen.
- `url_origen` (texto): Dirección exacta de la que se descargó el fichero original; vacío en los datos propios, que no tienen dirección pública.
- `fecha_descarga_utc` (fecha y hora): Momento de la descarga del fichero original; en los datos propios, solo el día. Formato o unidad: AAAA-MM-DDThh:mm:ssZ o AAAA-MM-DD.
- `sha256_origen` (texto): Huella SHA-256 del fichero original descargado; vacío en los datos propios, que salen de varios ficheros privados.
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
