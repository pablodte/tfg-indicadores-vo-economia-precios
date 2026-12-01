"""Utilidades comunes de los scripts de descarga.

Cada script deja el fichero original en datos/bruto/<fuente>/ (no se versiona),
escribe la muestra o la serie en datos/muestra/<fuente>/ y anota su procedencia
en datos/muestra/procedencia.csv.
"""
import csv
import datetime
import hashlib
import pathlib
import urllib.request

RAIZ = pathlib.Path(__file__).resolve().parents[2]
BRUTO = RAIZ / "datos" / "bruto"
MUESTRA = RAIZ / "datos" / "muestra"
PROCEDENCIA = MUESTRA / "procedencia.csv"
CATALOGO = RAIZ / "docs" / "catalogo_de_series.csv"
CAMPOS_CATALOGO = ["archivo", "serie", "descripcion", "unidad", "frecuencia", "primera_observacion",
                   "ultima_observacion", "observaciones", "origen", "url_origen"]
CAMPOS_PROCEDENCIA = ["archivo", "fuente", "url_origen", "fecha_descarga_utc", "sha256_origen",
                      "filas", "periodo", "transformacion"]
# Algunas webs oficiales rechazan clientes sin cabecera de navegador
CABECERAS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
                           "Chrome/130.0 Safari/537.36",
             "Accept-Language": "es-ES,es;q=0.9"}


def descargar(url, destino, forzar=False, cabeceras=None):
    """Descarga url en destino si no existe ya. Devuelve la ruta."""
    destino = pathlib.Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    if destino.exists() and destino.stat().st_size > 0 and not forzar:
        return destino
    peticion = urllib.request.Request(url, headers={**CABECERAS, **(cabeceras or {})})
    with urllib.request.urlopen(peticion, timeout=600) as respuesta, open(destino, "wb") as salida:
        while True:
            bloque = respuesta.read(1 << 20)
            if not bloque:
                break
            salida.write(bloque)
    return destino


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def fecha_descarga(ruta):
    """Fecha y hora (UTC) en que se guardó el fichero original."""
    t = datetime.datetime.fromtimestamp(pathlib.Path(ruta).stat().st_mtime, datetime.timezone.utc)
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def escribir_csv(ruta, cabecera, filas):
    ruta = pathlib.Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cabecera)
        w.writerows(filas)
    return ruta


def registrar(archivo, fuente, url, origen, filas, periodo, transformacion):
    """Añade o actualiza la fila de procedencia de un archivo de datos/muestra."""
    archivo = pathlib.Path(archivo)
    clave = archivo.relative_to(RAIZ).as_posix()
    registros = {}
    if PROCEDENCIA.exists():
        with open(PROCEDENCIA, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                registros[r["archivo"]] = r
    registros[clave] = {"archivo": clave, "fuente": fuente, "url_origen": url,
                        "fecha_descarga_utc": fecha_descarga(origen), "sha256_origen": sha256(origen),
                        "filas": filas, "periodo": periodo, "transformacion": transformacion}
    with open(PROCEDENCIA, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS_PROCEDENCIA, lineterminator="\n")
        w.writeheader()
        for k in sorted(registros):
            w.writerow(registros[k])


def registrar_series(archivo, series):
    """Añade o actualiza en docs/catalogo_de_series.csv las series de un archivo.

    series: lista de diccionarios con serie, descripcion, unidad, frecuencia, origen, url_origen
    y periodos (lista ordenada de periodos con dato).
    """
    clave = pathlib.Path(archivo).relative_to(RAIZ).as_posix()
    registros = {}
    if CATALOGO.exists():
        with open(CATALOGO, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                registros[(r["archivo"], r["serie"])] = r
    registros = {k: v for k, v in registros.items() if k[0] != clave}
    for s in series:
        periodos = s["periodos"]
        registros[(clave, s["serie"])] = {
            "archivo": clave, "serie": s["serie"], "descripcion": s["descripcion"], "unidad": s["unidad"],
            "frecuencia": s["frecuencia"], "primera_observacion": periodos[0], "ultima_observacion": periodos[-1],
            "observaciones": len(periodos), "origen": s["origen"], "url_origen": s["url_origen"]}
    with open(CATALOGO, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS_CATALOGO, lineterminator="\n")
        w.writeheader()
        for k in sorted(registros):
            w.writerow(registros[k])
