"""Genera el diccionario de variables (CSV y Markdown) a partir de los ficheros de docs/ y datos/muestra/.

Uso:  python src/generar_diccionario.py
Entradas: docs/dgt_microdatos_campos.csv (diseño de registro oficial de la DGT),
docs/dgt_tablas_de_codigos.csv, docs/catalogo_de_series.csv y datos/muestra/procedencia.csv.
Salidas: docs/diccionario_de_variables.csv y docs/diccionario_de_variables.md.
"""
import csv
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parents[1]
DOCS = RAIZ / "docs"
MUESTRA = RAIZ / "datos" / "muestra"

# Campo de la DGT -> tabla de códigos de docs/dgt_tablas_de_codigos.csv
TABLAS_DGT = {
    "COD_CLASE_MAT": "COD_CLASE_MAT", "COD_PROCEDENCIA_ITV": "COD_PROCEDENCIA", "COD_TIPO": "COD_TIPO",
    "COD_PROPULSION_ITV": "COD_PROPULSION", "COD_PROVINCIA_VEH": "COD_PROVINCIA_VEH",
    "COD_PROVINCIA_MAT": "COD_PROVINCIA_MAT", "CLAVE_TRAMITE": "CLAVE_TRAMITE", "SERVICIO": "SERVICIO",
    "IND_BAJA_DEF": "IND_BAJA_DEF", "CATEGORIA_VEHICULO_ELECTRICO": "CATEGORÍA_VEHÍCULO_ELÉCTRICO",
}
# Observaciones propias sobre los ficheros descargados (no proceden del documento oficial)
NOTAS_DGT = {
    "BASTIDOR_ITV": "En los ficheros de 2026 se ven diez caracteres y once asteriscos, no ocho como dice el diseño. "
                    "En los de 2014 el bastidor venía completo: el script lo deja igual que en 2026.",
    "RENTING": "En las muestras, S aparece en 87 (2014-12) y 172 (2026-10) de cada 1.000 matriculaciones "
               "y en 0 y 1 de cada 1.000 transferencias.",
    "FEC_TRAMITACION": "En las muestras está informada en todas las transferencias y solo en unas pocas matriculaciones.",
    "LOCALIDAD_VEHICULO": "Solo está informada en parte de los registros; el municipio figura siempre en MUNICIPIO "
                          "y COD_MUNICIPIO_INE_VEH.",
    "FEC_PRIM_MATRICULACION": "Informada en una parte pequeña de los registros de las muestras (entre 37 y 102 de cada 1.000).",
}
ARCHIVOS_DGT = "datos/muestra/dgt/transferencias_AAAAMM_muestra.csv y matriculaciones_AAAAMM_muestra.csv"

SERIE = ("serie", "texto", "Código de la serie en el organismo de origen; su descripción está en docs/catalogo_de_series.csv", "", "")
FECHA = ("fecha", "fecha", "Primer día del periodo al que se refiere el dato", "AAAA-MM-DD", "")
VALOR = ("valor", "numérico", "Valor de la serie tal como lo publica el origen", "la de la serie (véase el catálogo)", "")
OTROS = {
    "INE": ("datos/muestra/ine/ine_series.csv", [
        SERIE, FECHA,
        ("periodo", "texto", "Periodo de referencia", "AAAA-MM (mensual) o AAAA-Tn (trimestral)", ""),
        VALOR,
        ("tipo_dato", "texto", "Estado del dato según el INE", "", "Definitivo, Provisional")]),
    "Seguridad Social": ("datos/muestra/seguridad_social/afiliacion_media_provincias.csv", [
        FECHA,
        ("periodo", "texto", "Mes de referencia", "AAAA-MM", ""),
        ("cod_provincia", "texto", "Código de provincia de la Seguridad Social (coincide con el del INE); 00 es el total nacional", "dos dígitos", "00 a 52"),
        ("provincia", "texto", "Nombre de la provincia", "", ""),
        ("afiliados_medios", "numérico", "Media mensual de afiliados en alta laboral, todos los regímenes y ambos sexos", "personas", "")]),
    "Banco de España": ("datos/muestra/banco_de_espana/bde_series.csv", [
        SERIE, FECHA, ("periodo", "texto", "Mes de referencia", "AAAA-MM", ""), VALOR]),
    "OCDE": ("datos/muestra/ocde/ocde_cli_espana.csv", [
        SERIE, FECHA, ("periodo", "texto", "Mes de referencia", "AAAA-MM", ""), VALOR]),
    "Eurostat": ("datos/muestra/eurostat/eurostat_ipca_coches_segunda_mano.csv", [
        SERIE, FECHA, ("periodo", "texto", "Mes de referencia", "AAAA-MM", ""), VALOR]),
    "AUTO1 Group": ("datos/muestra/auto1/auto1_indice_precios.csv", [
        ("serie", "texto", "Identificador de la serie. AUTO1 Group no le asigna código: se usa AUTO1_GROUP_PRICE_INDEX", "", ""),
        FECHA, ("periodo", "texto", "Mes de referencia", "AAAA-MM", ""), VALOR]),
    "coches.net": ("datos/muestra/cochesnet/cochesnet_precio_medio_oferta.csv", [
        ("edicion", "texto", "Edición del informe de la que sale la fila, identificada por su último mes con dato; "
                             "su portada, la dirección del PDF y su huella están en cochesnet_ediciones.csv", "AAAA-MM", ""),
        ("periodo", "texto", "Mes al que se refiere el precio", "AAAA-MM", ""),
        FECHA,
        ("precio_medio_eur", "numérico", "Precio medio de oferta de los vehículos de ocasión anunciados en coches.net "
                                         "ese mes, según esa edición", "euros", ""),
        ("variacion_interanual_pct", "numérico", "Variación del precio medio respecto al mismo mes del año anterior, tal como "
                                                 "la publica esa edición y con sus mismos decimales; vacío si la edición "
                                                 "no la da para ese mes", "porcentaje", "")]),
    "coches.net (ediciones)": ("datos/muestra/cochesnet/cochesnet_ediciones.csv", [
        ("edicion", "texto", "Último mes con dato de la edición", "AAAA-MM", ""),
        ("portada", "texto", "Título de la portada del informe. Las ediciones publicadas hasta diciembre de 2025 llevan "
                             "el mes de publicación; las publicadas desde febrero de 2026, el mes de los datos", "", ""),
        ("fecha_pdf", "fecha", "Fecha de creación que figura en el propio PDF", "AAAA-MM-DD", ""),
        ("url", "texto", "Dirección del PDF", "", ""),
        ("sha256", "texto", "Huella SHA-256 del PDF descargado", "", ""),
        ("paginas_grafico", "texto", "Página o páginas del PDF donde está el gráfico transcrito", "", ""),
        ("primer_mes", "texto", "Primer mes transcrito de la edición", "AAAA-MM", ""),
        ("ultimo_mes", "texto", "Último mes transcrito de la edición", "AAAA-MM", ""),
        ("meses", "numérico", "Número de meses transcritos de la edición", "", "")]),
    "coches.net (indicadores)": ("datos/muestra/cochesnet/cochesnet_indicadores.csv", [
        ("edicion", "texto", "Edición del informe: último mes con dato, como en cochesnet_ediciones.csv", "AAAA-MM", ""),
        ("periodo", "texto", "Mes o año al que se refiere el valor. Puede ser anterior a la edición cuando el informe da "
                             "una cifra de un mes pasado; así se ven las revisiones de una edición a otra", "AAAA-MM o AAAA", ""),
        ("bloque", "texto", "Apartado del informe", "",
         "vehículo nuevo, vehículo de ocasión, oferta y demanda en coches.net, precio de oferta"),
        ("indicador", "texto", "Código del indicador (61 distintos); su significado va en la columna descripcion", "", ""),
        ("descripcion", "texto", "Qué mide el indicador", "", ""),
        ("comparacion", "texto", "Base de la variación, tal como la indica el informe; vacío en los niveles. «no indicada» "
                                 "cuando el texto no la dice", "",
         "interanual, mensual, frente al trimestre anterior, no indicada"),
        ("valor", "numérico", "Valor publicado, sin transformar", "", ""),
        ("unidad", "texto", "Unidad del valor", "", "unidades, %, euros"),
        ("fuente_dato", "texto", "Origen del dato según el informe", "", "DGT, Ideauto, coches.net, coches.net (barómetro)"),
        ("pagina", "numérico", "Página del PDF de la edición", "", ""),
        ("cita", "texto", "Frase literal del PDF de la que sale el valor", "", ""),
        ("nota", "texto", "Aclaraciones: redondeos del texto, cifras que el informe da como «más de», categorías distintas", "", "")]),
    "Subastas (datos propios)": ("datos/muestra/propios/subastas_lotes.csv", [
        ("id_lote", "texto", "Código del lote. Un mismo lote conserva su código en capturas posteriores. No guarda relación "
                             "con la matrícula ni con el bastidor", "L y seis cifras", ""),
        ("id_vehiculo", "texto", "Código del coche. Es el mismo en todas las plataformas en que se publica y en las tablas de "
                                 "anuncios y ventas", "C y seis cifras", ""),
        ("fecha_captura", "fecha", "Día de la descarga", "AAAA-MM-DD", ""),
        ("plataforma", "texto", "Plataforma de subastas, codificada", "", "P1, P2, P3, P4"),
        ("vendedor", "texto", "Entidad que vende el lote (sociedad de renting o entidad financiera), codificada. Cuando la "
                              "plataforma no lo indica se toma de la publicación del mismo coche en otra plataforma", "",
         "V1, V2, V3, otro o sin identificar"),
        ("canal", "texto", "Canal de venta dentro de la plataforma, tal como lo nombra (solo P2)", "", "renting"),
        ("modalidad", "texto", "Tipo de venta, agrupado en categorías genéricas", "",
         "subasta, subasta sin negociación, adjudicación en el día, subasta abierta, precio fijo"),
        ("cierre", "fecha y hora", "Fecha y hora de cierre del lote. Vacío en P1 y P4, que no la exportan. P2 da el día de la "
                                   "semana: la fecha es el primer día con ese nombre a partir de la captura", "AAAA-MM-DD hh:mm", ""),
        ("cierre_prorrogable", "texto", "Si el cierre se alarga cuando entran pujas en los últimos minutos (solo P2)", "", "sí, no"),
        ("marca", "texto", "Marca, en mayúsculas, sin tildes y con el mismo nombre en todas las fuentes", "", ""),
        ("modelo_version", "texto", "Modelo y versión tal como los publica la plataforma. En P2 el texto incluye además "
                                    "combustible, potencia, puertas, cambio y color", "", ""),
        ("tipo_vehiculo", "texto", "Tipo de vehículo según la plataforma; vacío en P1", "", "turismo, comercial"),
        ("carroceria", "texto", "Carrocería, agrupada en categorías comunes a todas las fuentes (P1 y P4)", "",
         "berlina, familiar, pequeño o compacto, SUV, 4x4 o pick-up, coupé, cabrio, monovolumen, comercial, otro"),
        ("combustible", "texto", "Combustible (P2 y P4). En P2 se lee del texto de la versión y queda vacío cuando la "
                                 "plataforma pone «Desconocido»", "",
         "diésel, gasolina, híbrido, híbrido enchufable, eléctrico, GLP, gas natural, otro"),
        ("cambio", "texto", "Tipo de cambio (P1, P2 y P4)", "", "manual, automático"),
        ("potencia_cv", "numérico", "Potencia del motor (P2, cuando el texto la da en CV, y P4)", "CV", ""),
        ("fecha_matriculacion", "texto", "Mes de la primera matriculación", "AAAA-MM", ""),
        ("km", "numérico", "Kilómetros declarados", "km", ""),
        ("color", "texto", "Color tal como lo publica la plataforma; en P2, unas veces en español y otras en inglés", "", ""),
        ("provincia", "texto", "Provincia donde está el coche (P2 y P4; en P4 se deduce del nombre de la campa)", "", ""),
        ("regimen_iva", "texto", "Régimen de IVA del lote", "", "IVA incluido, REBU"),
        ("precio_salida_eur", "numérico", "Precio de salida (P4) o precio mínimo de la subasta (P1)", "euros", ""),
        ("precio_fijo_eur", "numérico", "Precio de los lotes que se venden a precio fijo (P1)", "euros", ""),
        ("puja_vigente_eur", "numérico", "Puja más alta en el momento de la captura (P2). Si nadie ha pujado, es el precio "
                                         "de salida. Cambia hasta el cierre", "euros", ""),
        ("precio_incluye_gastos_gestion", "texto", "Si el precio publicado incluye los gastos de gestión de la plataforma; "
                                                   "vacío cuando la plataforma no lo indica", "", "no"),
        ("valor_opciones_eur", "numérico", "Precio total de las opciones del coche según la plataforma (P4)", "euros", ""),
        ("co2_g_km", "numérico", "Emisiones de CO2 (P4)", "g/km", ""),
        ("danos_declarados", "texto", "Daños del informe de peritación, separados por « ; », cada uno como pieza / daño / "
                                      "reparación, en inglés y tal como se publican (P3)", "", ""),
        ("n_danos", "numérico", "Número de daños declarados (P3)", "", "")]),
    "Anuncios (datos propios)": ("datos/muestra/propios/anuncios.csv", [
        ("id_anuncio", "texto", "Código del anuncio", "A y cinco cifras", ""),
        ("id_vehiculo", "texto", "Código del coche, el mismo que en las tablas de subastas y ventas", "C y seis cifras", ""),
        ("enlace_vehiculo", "texto", "Cómo se ha identificado el coche del anuncio: por la matrícula que da el portal, o por "
                                     "coincidir marca, kilómetros y precio con un único anuncio que sí la da. Vacío si no se "
                                     "ha podido enlazar: el anuncio cuenta como un coche aparte", "", "matrícula, marca, km y precio"),
        ("portal", "texto", "Dónde está publicado el anuncio. coches.net PRO es el panel profesional de coches.net, desde el "
                            "que se publica también en Milanuncios", "", "coches.net PRO, Autocasión, web propia"),
        ("publicado_cochesnet", "texto", "Si el anuncio estaba publicado en coches.net el día de la extracción (solo coches.net PRO)", "", "sí, no"),
        ("publicado_milanuncios", "texto", "Si el anuncio estaba publicado en Milanuncios el día de la extracción (solo coches.net PRO)", "", "sí, no"),
        ("estado", "texto", "Estado del anuncio el día de la extracción. Los paneles de coches.net y Autocasión solo distinguen "
                            "publicado y no publicado; la web distingue en venta, en preparación y vendido (incluye los reservados)",
         "", "publicado, no publicado, en venta, en preparación, vendido"),
        ("fecha_publicacion", "fecha", "Alta del anuncio. Autocasión solo la muestra en los anuncios activos", "AAAA-MM-DD", ""),
        ("fecha_baja", "fecha", "Baja del anuncio (solo algunos de la web)", "AAAA-MM-DD", ""),
        ("precio_eur", "numérico", "Precio al contado anunciado el día de la extracción", "euros", ""),
        ("marca", "texto", "Marca, con el mismo nombre en todas las fuentes", "", ""),
        ("modelo", "texto", "Modelo tal como lo publica el portal", "", ""),
        ("version", "texto", "Versión tal como la publica el portal (a veces recortada por el propio panel)", "", ""),
        ("anio_matriculacion", "numérico", "Año de la primera matriculación", "AAAA", ""),
        ("mes_matriculacion", "numérico", "Mes de la primera matriculación (solo Autocasión)", "MM", ""),
        ("km", "numérico", "Kilómetros anunciados", "km", ""),
        ("combustible", "texto", "Combustible", "", "diésel, gasolina, híbrido, híbrido enchufable, eléctrico, gas natural, otro"),
        ("cambio", "texto", "Tipo de cambio", "", "manual, automático"),
        ("potencia_cv", "numérico", "Potencia del motor", "CV", ""),
        ("carroceria", "texto", "Carrocería, agrupada en las mismas categorías que las subastas", "", ""),
        ("puertas", "numérico", "Número de puertas", "", ""),
        ("plazas", "numérico", "Número de plazas", "", ""),
        ("etiqueta_dgt", "texto", "Etiqueta medioambiental de la DGT", "", "0, ECO, C, B"),
        ("garantia_meses", "numérico", "Garantía ofrecida", "meses", ""),
        ("iva_deducible", "texto", "Si el anuncio indica IVA deducible (Autocasión y web)", "", "sí, no"),
        ("n_fotos", "numérico", "Número de fotos del anuncio", "", ""),
        ("visitas", "numérico", "Visitas acumuladas por el anuncio desde su publicación; en coches.net PRO, suma de coches.net "
                                "y Milanuncios", "", ""),
        ("contactos_total", "numérico", "Contactos recibidos por el anuncio (llamadas, mensajes, WhatsApp y otros), acumulados", "", ""),
        ("contactos_telefono", "numérico", "Llamadas recibidas (solo coches.net PRO)", "", ""),
        ("contactos_mensaje", "numérico", "Mensajes recibidos (solo coches.net PRO)", "", ""),
        ("contactos_whatsapp", "numérico", "Contactos por WhatsApp (solo coches.net PRO)", "", ""),
        ("favoritos", "numérico", "Veces que el anuncio se ha guardado como favorito", "", ""),
        ("destacado", "texto", "Si el anuncio tenía activo un producto de visibilidad de pago el día de la extracción; en "
                               "coches.net PRO solo se anota el sí", "", "sí, no"),
        ("fecha_extraccion", "fecha", "Día de la lectura del panel", "AAAA-MM-DD", "")]),
    "Ventas (datos propios)": ("datos/muestra/propios/ventas.csv", [
        ("id_venta", "texto", "Código de la venta", "S y cinco cifras", ""),
        ("id_vehiculo", "texto", "Código del coche, el mismo que en las tablas de subastas y anuncios. Tres coches se "
                                 "vendieron dos veces y tienen dos filas", "C y seis cifras", ""),
        ("fuente", "texto", "De dónde sale la venta: el programa de contabilidad de 2024-2025, el de 2026 completado con el "
                            "panel de gestión, o solo el panel cuando la factura no estaba en la descarga", "", "Odoo, Holded y panel, panel"),
        ("mes_venta", "texto", "Mes de la factura de venta", "AAAA-MM", ""),
        ("marca", "texto", "Marca, con el mismo nombre en todas las fuentes", "", ""),
        ("modelo_version", "texto", "Modelo y versión tal como figuran en la factura, sin la matrícula", "", ""),
        ("anio_matriculacion", "numérico", "Año de la primera matriculación, tomado de los anuncios del coche; vacío si no "
                                           "tiene anuncio enlazado", "AAAA", ""),
        ("km", "numérico", "Kilómetros anunciados, tomados de los anuncios del coche", "km", ""),
        ("combustible", "texto", "Combustible, tomado de los anuncios del coche", "", ""),
        ("cambio", "texto", "Tipo de cambio, tomado de los anuncios del coche", "", ""),
        ("potencia_cv", "numérico", "Potencia, tomada de los anuncios del coche", "CV", ""),
        ("carroceria", "texto", "Carrocería, tomada de los anuncios del coche", "", ""),
        ("fuente_atributos", "texto", "Portales de los que salen los atributos anteriores", "", ""),
        ("precio_venta_total_eur", "numérico", "Importe total de la factura de venta, impuestos incluidos. En REBU suma la "
                                               "línea del coche y la de costes y adecuaciones", "euros", ""),
        ("base_imponible_eur", "numérico", "Base imponible total de la factura, tal como la registra el programa de contabilidad",
         "euros", ""),
        ("regimen_iva", "texto", "Régimen de IVA de la venta. «sin IVA desglosado»: la factura no lleva impuesto ni línea de "
                                 "costes REBU", "", "general, REBU, exenta (entrega intracomunitaria), sin IVA desglosado"),
        ("tipo_cliente", "texto", "Tipo de comprador", "", "particular, empresa"),
        ("canal_compra", "texto", "De dónde compró el coche Auto DMD Care. V1 a V3 son los mismos vendedores codificados de "
                                  "las subastas. En 2024-2025 solo consta cuando la factura de compra lleva la matrícula", "",
         "V1, V2, V3, particular, gestión de venta, subasta (otra plataforma), subasta (sin identificar), otro"),
        ("gestion_venta", "texto", "Si el coche era de un cliente y la empresa lo vendió por él (2026)", "", "sí, no"),
        ("vehiculo_a_cuenta", "texto", "«sí» si el panel anota que el comprador entregó otro coche como parte del pago (2026)", "", "sí"),
        ("dias_en_stock", "numérico", "Días en stock según el panel de gestión (2026)", "días", ""),
        ("canal_venta", "texto", "Por dónde llegó el comprador, según el panel de gestión (2026, solo parte de las ventas)", "", "")]),
    "Procedencia": ("datos/muestra/procedencia.csv", [
        ("archivo", "texto", "Archivo de datos/muestra al que se refiere la fila", "", ""),
        ("fuente", "texto", "Organismo y conjunto de datos de origen", "", ""),
        ("url_origen", "texto", "Dirección exacta de la que se descargó el fichero original; vacío en los datos propios, "
                                "que no tienen dirección pública", "", ""),
        ("fecha_descarga_utc", "fecha y hora", "Momento de la descarga del fichero original; en los datos propios, solo el día",
         "AAAA-MM-DDThh:mm:ssZ o AAAA-MM-DD", ""),
        ("sha256_origen", "texto", "Huella SHA-256 del fichero original descargado; vacío en los datos propios, que salen de "
                                   "varios ficheros privados", "", ""),
        ("filas", "numérico", "Filas de datos del archivo, sin la cabecera", "", ""),
        ("periodo", "texto", "Periodo que cubre el archivo", "", ""),
        ("transformacion", "texto", "Qué se ha hecho con el fichero original para obtener el archivo", "", "")]),
    "Catálogo de series": ("docs/catalogo_de_series.csv", [
        ("archivo", "texto", "Archivo de datos/muestra que contiene la serie", "", ""),
        ("serie", "texto", "Código de la serie en el organismo de origen", "", ""),
        ("descripcion", "texto", "Descripción de la serie según el origen", "", ""),
        ("unidad", "texto", "Unidad de medida según el origen", "", ""),
        ("frecuencia", "texto", "Frecuencia de la serie", "", "mensual, trimestral"),
        ("primera_observacion", "texto", "Primer periodo con dato", "", ""),
        ("ultima_observacion", "texto", "Último periodo con dato", "", ""),
        ("observaciones", "numérico", "Número de periodos con dato", "", ""),
        ("origen", "texto", "Organismo, estadística y tabla de origen", "", ""),
        ("url_origen", "texto", "Dirección de descarga de la serie", "", "")]),
}
# Explicación de las fuentes que no se descargan como un fichero de datos
NOTAS = {
    "AUTO1 Group": "AUTO1 Group no publica un fichero de datos: la serie completa está escrita en el código del gráfico "
                   "de la página del índice y el script la lee de ahí. Es un índice de precios mayoristas, calculado con "
                   "las transacciones de la propia empresa en Europa, no solo en España.",
    "coches.net": "Cada informe mensual trae un gráfico con el precio medio de oferta de los últimos meses (trece, por lo "
                  "general) y su variación interanual. Las cifras están rotuladas dentro de una imagen, así que se han transcrito a mano "
                  "de los PDF, edición por edición. El script comprueba que cada edición trae meses consecutivos y que la "
                  "variación publicada coincide con la que resulta de los precios cuando el informe da los dos meses.\n\n"
                  "El archivo conserva lo publicado en cada edición y no elige un valor por mes, porque coches.net ha "
                  "recalculado la serie. La edición con datos de febrero de 2026 da para los mismos meses precios entre "
                  "un 0,3 % y un 1,2 % más altos que las anteriores y variaciones interanuales distintas (octubre de 2025: "
                  "+5,28 % antes y +4,0 % después). Las ediciones hasta la de enero de 2026 cubren de enero de 2023 a enero "
                  "de 2026 con diferencias de 1 a 3 euros entre ellas; las posteriores, de febrero de 2025 a octubre de 2026. "
                  "Cómo se empalman los dos tramos se decidirá en la ingeniería del dato.\n\n"
                  "Antes de la edición con datos de enero de 2025 el informe calculaba el precio medio de otra manera, con "
                  "valores en torno a 20.500 euros. Las ediciones 2025-02 y 2025-03 (portadas de marzo y abril de 2025) avisan del cambio de metodología. "
                  "Esos valores no son comparables y no se incluyen.",
    "coches.net (indicadores)":
        "Además del gráfico de precio, cada informe Mobility Trends da en su texto las cifras del mes: ventas de turismos "
        "de ocasión según Ideauto (total, variación, acumulado del año y reparto por combustible y antigüedad), "
        "matriculaciones de turismos nuevos según la DGT (solo en las ediciones de 2025), la variación de la oferta y de "
        "la demanda en coches.net y el precio medio de oferta, total y por combustible y antigüedad. El archivo recoge "
        "esas cifras con una fila por edición, periodo e indicador, para compararlas de un mes a otro y de una edición a "
        "otra. No todas las ediciones dan las mismas: el número de ediciones de cada indicador va de 1 a 12.\n\n"
        "Solo se recogen cifras escritas en el texto, no las que hay que leer en un gráfico, ni las que el informe da de "
        "forma aproximada («casi el 12%»). Cada fila lleva la frase literal y la página, y el script comprueba que la "
        "frase está en esa página del PDF. coches.net no siempre dice la base de las variaciones de oferta y demanda: "
        "en la edición de febrero de 2025 la demanda es mensual y desde la de marzo de 2025, cuando la indica, interanual. Las "
        "cifras de meses pasados permiten ver revisiones: las ventas de octubre de 2025 son 223.416 en su edición y "
        "227.076 en la de octubre de 2026. Quedan fuera las encuestas de cada mes, que no se repiten, y los gráficos de "
        "oferta y demanda por combustible y antigüedad, que no llevan cifras.",
    "Subastas (datos propios)":
        "Captura propia del 2 de diciembre de 2026: los lotes publicados ese día en cuatro plataformas profesionales de "
        "subastas de vehículos de ocasión a las que tiene acceso Auto DMD Care, con cierre entre el 3 y el 8 de diciembre. "
        "Son 1.437 lotes y 1.093 coches distintos: una de las plataformas (P2) publica también lotes de las otras tres, así "
        "que 344 coches aparecen dos veces (84 de P1, los 80 de P3 y 180 de P4). El mismo coche se reconoce por la matrícula o el bastidor cuando las dos plataformas los "
        "exportan y, si no, por marca, kilómetros y mes de matriculación. Los coches de P1 que vende V2 aparecen en P2 con un "
        "precio 200 euros más alto en 77 de 84 casos, y los de P4, con una puja 400 euros por encima del precio de salida en "
        "165 de 180.\n\n"
        "Las plataformas y los vendedores van codificados (P1 a P4 y V1 a V3) y la matrícula, el bastidor, el número de "
        "catálogo y el enlace al lote se eliminan; la tabla que relaciona cada código con su origen es privada. Cada "
        "plataforma exporta campos distintos: la descripción de cada variable dice cuáles la traen. No se observa el precio "
        "final de adjudicación, sino el precio de salida, el precio fijo o la puja vigente en el momento de la captura, ni el "
        "equipamiento, que ninguna plataforma exporta.",
    "Anuncios (datos propios)":
        "Lectura en pantalla, en modo de solo lectura, de los anuncios de Auto DMD Care el 2 de diciembre de 2026: los 155 "
        "insertados desde enero de 2024 en el panel profesional de coches.net (quedan fuera 97 anteriores), los 71 de "
        "Autocasión y los 97 de la web de la empresa. Hay una fila por anuncio y portal, 323 en total, que corresponden a 181 "
        "coches: el mismo coche suele anunciarse en varios portales. La matrícula solo se usa para enlazar los anuncios del "
        "mismo coche entre sí y con las ventas, y se elimina; también la referencia del anuncio en cada portal. De los "
        "interesados solo se recogen los recuentos de contactos, nunca sus datos.\n\n"
        "En siete anuncios de coches.net la ficha tiene desmarcado «Impuestos incluidos», así que su precio podría no "
        "incluir el IVA; se recoge tal cual.",
    "Ventas (datos propios)":
        "Ventas de vehículos de Auto DMD Care facturadas entre enero de 2024 y noviembre de 2026: 133 ventas (45 en 2024, 44 "
        "en 2025 y 44 en 2026), incluidas tres motos. Las de 2024 y 2025 salen del programa de contabilidad que la empresa "
        "usaba entonces (Odoo); las de 2026, de Holded, completadas con el panel de gestión de la empresa, que añade el canal "
        "de compra, el de venta y los días en stock. Una venta es una factura con una línea de coche. Cuando una factura se "
        "anula con una rectificativa o se vuelve a emitir, cuenta la última.\n\n"
        "Se eliminan el cliente, la matrícula, el número de factura y el día. El precio de compra, los gastos y el margen de "
        "cada coche no se publican. Las facturas no traen los atributos del coche: el año, los kilómetros y el resto se toman "
        "de sus anuncios cuando el coche tiene alguno enlazado.",
}
# Año base de los índices, comprobado con los propios datos (media anual igual a 100)
BASES = {"CNTR6652": "2020 = 100", "CNTR7161": "2020 = 100", "IPC290751": "2025 = 100", "IPC291515": "2025 = 100",
         "IPV1209": "2025 = 100"}


def leer(ruta):
    with open(ruta, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main():
    campos = leer(DOCS / "dgt_microdatos_campos.csv")
    codigos = leer(DOCS / "dgt_tablas_de_codigos.csv")
    series = leer(DOCS / "catalogo_de_series.csv")
    procedencia = {r["archivo"]: r for r in leer(MUESTRA / "procedencia.csv")}
    n_codigos = {}
    for c in codigos:
        n_codigos[c["tabla"]] = n_codigos.get(c["tabla"], 0) + 1

    filas = [["DGT", ARCHIVOS_DGT, "NUM_LINEA_ORIGEN", "numérico",
              "Número de línea del registro en el fichero original de la DGT; permite localizar cada registro de la muestra",
              "", "", "", "Añadido por el script"]]
    for c in campos:
        tabla = TABLAS_DGT.get(c["campo"], "")
        valores = f"Tabla {tabla} de docs/dgt_tablas_de_codigos.csv" if tabla else ""
        filas.append(["DGT", ARCHIVOS_DGT, c["campo"], f"texto ({c['longitud']} caracteres en origen)",
                      c["descripcion_oficial"], c["formato_oficial"], valores, c["nombre_oficial"], NOTAS_DGT.get(c["campo"], "")])
    for conjunto, (archivo, variables) in OTROS.items():
        for nombre, tipo, descripcion, formato, valores in variables:
            filas.append([conjunto, archivo, nombre, tipo, descripcion, formato, valores, "", ""])
    with open(DOCS / "diccionario_de_variables.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["conjunto", "archivo", "variable", "tipo", "descripcion", "unidad_o_formato", "valores",
                    "nombre_en_origen", "notas"])
        w.writerows(filas)

    md = ["# Diccionario de variables", "",
          "Describe cada archivo de `datos/muestra/` y sus variables. La versión para tratar con un programa es "
          "[`diccionario_de_variables.csv`](diccionario_de_variables.csv), con una fila por variable; las series "
          "temporales se describen una a una en [`catalogo_de_series.csv`](catalogo_de_series.csv). Este documento se "
          "genera con `src/generar_diccionario.py`.", "",
          "Los valores no se transforman respecto del origen, salvo en los datos propios, que se anonimizan y unifican "
          "como se explica en su apartado. Las fechas de las series se escriben como `AAAA-MM-DD` "
          "(primer día del periodo). En los microdatos de la DGT se conservan como vienen (`DDMMAAAA`).", ""]

    md += ["## DGT: microdatos de transferencias y matriculaciones", "",
           "Archivos: `datos/muestra/dgt/transferencias_201412_muestra.csv`, `transferencias_202610_muestra.csv`, "
           "`matriculaciones_201412_muestra.csv` y `matriculaciones_202610_muestra.csv`.", "",
           "Cada archivo es una muestra aleatoria de 1.000 registros del fichero mensual de la DGT. Un registro es un "
           "trámite sobre un vehículo: un cambio de titularidad (transferencias) o una matriculación. Los dos ficheros "
           "comparten el mismo diseño de registro, de 69 campos y 714 caracteres, que es el del documento oficial "
           "«Interfaz de envío de datos» (versión de febrero de 2026). El diseño completo, con posiciones y longitudes, "
           "está en [`dgt_microdatos_campos.csv`](dgt_microdatos_campos.csv) y los códigos, en "
           "[`dgt_tablas_de_codigos.csv`](dgt_tablas_de_codigos.csv).", ""]
    for nombre in ("transferencias_201412", "transferencias_202610", "matriculaciones_201412", "matriculaciones_202610"):
        p = procedencia[f"datos/muestra/dgt/{nombre}_muestra.csv"]
        n, total, semilla = re.search(r"de (\d+) registros de (\d+) \(semilla (\d+)\)", p["transformacion"]).groups()
        md.append(f"- `{nombre}_muestra.csv`: mes {p['periodo']}; {int(n):,} registros elegidos al azar entre "
                  f"{int(total):,} (semilla {semilla}).".replace(",", "."))
    md += ["", "Variables (nombre en el archivo; entre paréntesis, longitud en origen):", "",
           "- `NUM_LINEA_ORIGEN`: número de línea del registro en el fichero original. Lo añade el script para que "
           "cada registro de la muestra pueda localizarse en el origen."]
    for c in campos:
        linea = f"- `{c['campo']}` ({c['longitud']}): {c['descripcion_oficial'].rstrip('.')}."
        if c["formato_oficial"] and "anexo" not in c["formato_oficial"].lower():
            linea += f" Formato: {c['formato_oficial'].rstrip('.')}."
        tabla = TABLAS_DGT.get(c["campo"])
        if tabla:
            linea += f" Códigos: tabla `{tabla}` ({n_codigos[tabla]} valores)."
        if c["campo"] in NOTAS_DGT:
            linea += " Nota: " + NOTAS_DGT[c["campo"]]
        if c["nombre_oficial"] != c["campo"]:
            linea += f" Nombre oficial: `{c['nombre_oficial']}`."
        md.append(linea)
    md += ["", "Códigos más usados en el trabajo:", ""]
    for tabla, titulo in (("COD_PROPULSION", "Propulsión (`COD_PROPULSION_ITV`)"), ("CLAVE_TRAMITE", "Trámite (`CLAVE_TRAMITE`)"),
                          ("CATEGORÍA_VEHÍCULO_ELÉCTRICO", "Categoría de vehículo eléctrico")):
        valores = "; ".join(f"{c['codigo']} = {c['descripcion']}" for c in codigos if c["tabla"] == tabla)
        md.append(f"- {titulo}: {valores}.")
    md.append(f"- Tipo de vehículo (`COD_TIPO`): 40 = turismo; los {n_codigos['COD_TIPO']} códigos están en la tabla.")
    md.append("- Titular (`PERSONA_FISICA_JURIDICA`): D = persona física; X = persona jurídica.")
    md.append("- Renting (`RENTING`): S = vehículo destinado a renting; N o en blanco = no destinado a renting.")
    md.append("")

    titulos = {"INE": "INE: contabilidad trimestral, IPC, coste salarial y precio de la vivienda",
               "Seguridad Social": "Seguridad Social: afiliación media por provincia",
               "Banco de España": "Banco de España: crédito al consumo y su tipo de interés",
               "OCDE": "OCDE: indicador adelantado compuesto de España",
               "Eurostat": "Eurostat: IPC armonizado de automóviles de segunda mano",
               "AUTO1 Group": "AUTO1 Group: índice de precios mayoristas de vehículos usados en Europa",
               "coches.net": "coches.net: precio medio de oferta del vehículo de ocasión",
               "coches.net (ediciones)": "coches.net: ediciones del informe Mobility Trends usadas",
               "coches.net (indicadores)": "coches.net: cifras de los informes Mobility Trends por edición",
               "Subastas (datos propios)": "Datos propios: lotes de subastas profesionales",
               "Anuncios (datos propios)": "Datos propios: anuncios de Auto DMD Care",
               "Ventas (datos propios)": "Datos propios: ventas de Auto DMD Care",
               "Procedencia": "Procedencia de cada archivo", "Catálogo de series": "Catálogo de series"}
    for conjunto, (archivo, variables) in OTROS.items():
        md += [f"## {titulos[conjunto]}", "", f"Archivo: `{archivo}`."]
        p = procedencia.get(archivo)
        if p:
            md.append(f"{p['filas']} filas. {p['transformacion'].split(';')[0]}.")
        if conjunto in NOTAS:
            md += ["", NOTAS[conjunto]]
        md += ["", "Variables:", ""]
        for nombre, tipo, descripcion, formato, valores in variables:
            linea = f"- `{nombre}` ({tipo}): {descripcion}."
            if formato:
                linea += f" Formato o unidad: {formato}."
            if valores:
                linea += f" Valores: {valores}."
            md.append(linea)
        propias = [s for s in series if s["archivo"] == archivo]
        if propias:
            md += ["", "Series:", ""]
            for s in propias:
                unidad = s["unidad"] + (f", {BASES[s['serie']]}" if s["serie"] in BASES else "")
                md.append(f"- `{s['serie']}`: {s['descripcion'].rstrip('.')}. Unidad: {unidad}. {s['frecuencia'].capitalize()}, "
                          f"de {s['primera_observacion']} a {s['ultima_observacion']} ({s['observaciones']} observaciones). "
                          f"Origen: {s['origen']}.")
        md.append("")

    (DOCS / "diccionario_de_variables.md").write_text("\n".join(md), encoding="utf-8")
    print(f"diccionario: {len(filas)} variables; {len(series)} series; {len(codigos)} códigos de la DGT")


if __name__ == "__main__":
    main()
