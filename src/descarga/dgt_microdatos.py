"""Muestra aleatoria de los microdatos mensuales de la DGT (transferencias y matriculaciones).

Uso:  python src/descarga/dgt_microdatos.py [AAAAMM ...]
Sin argumentos procesa el primer mes publicado (201412) y el último disponible al
preparar el anteproyecto (202610).

Los ficheros de la DGT son de ancho fijo (714 caracteres por registro, ISO-8859-1).
El diseño de registro se lee de docs/dgt_microdatos_campos.csv, que reproduce el
documento oficial. Los valores no se transforman: solo se quitan los espacios de
relleno. El bastidor se deja como lo publica la DGT desde febrero de 2025 (diez
primeros caracteres y el resto con asteriscos), también en los meses anteriores.
"""
import csv
import random
import sys
import zipfile

from comun import BRUTO, MUESTRA, RAIZ, descargar, escribir_csv, registrar

URL = "https://www.dgt.es/microdatos/salida/{anio}/{mes}/vehiculos/{carpeta}/export_mensual_{tipo}_{aaaamm}.zip"
TIPOS = {"trf": ("transferencias", "transferencias"), "mat": ("matriculaciones", "matriculaciones")}
MESES = ["201412", "202610"]
TAMANO_MUESTRA = 1000
SEMILLA = 20261201
LONGITUD_REGISTRO = 714


def leer_diseno():
    with open(RAIZ / "docs" / "dgt_microdatos_campos.csv", encoding="utf-8", newline="") as f:
        campos = [(r["campo"], int(r["posicion_inicial"]) - 1, int(r["posicion_final"])) for r in csv.DictReader(f)]
    assert campos[-1][2] == LONGITUD_REGISTRO
    return campos


def muestrear(ruta_zip, n, semilla):
    """Muestreo de reserva en una sola pasada. Devuelve (muestra, líneas, válidos)."""
    azar = random.Random(semilla)
    reserva, lineas, validos = [], 0, 0
    with zipfile.ZipFile(ruta_zip) as z:
        nombre = z.namelist()[0]
        with z.open(nombre) as f:
            for cruda in f:
                lineas += 1
                registro = cruda.rstrip(b"\r\n")
                if len(registro) != LONGITUD_REGISTRO:   # cabecera u otra línea que no es un registro
                    continue
                validos += 1
                if len(reserva) < n:
                    reserva.append((lineas, registro))
                else:
                    j = azar.randrange(validos)
                    if j < n:
                        reserva[j] = (lineas, registro)
    reserva.sort()
    return reserva, lineas, validos


def enmascarar_bastidor(valor):
    valor = valor.strip()
    if not valor or "*" in valor:
        return valor, False
    return valor[:10] + "*" * 11, len(valor) > 10


def procesar(tipo, aaaamm, campos):
    carpeta, nombre = TIPOS[tipo]
    url = URL.format(anio=aaaamm[:4], mes=int(aaaamm[4:]), carpeta=carpeta, tipo=tipo, aaaamm=aaaamm)
    ruta_zip = descargar(url, BRUTO / "dgt" / f"export_mensual_{tipo}_{aaaamm}.zip")
    muestra, lineas, validos = muestrear(ruta_zip, TAMANO_MUESTRA, SEMILLA)
    filas, enmascarados = [], 0
    for num_linea, registro in muestra:
        texto = registro.decode("iso-8859-1")
        fila = [num_linea]
        for campo, ini, fin in campos:
            valor = texto[ini:fin].strip()
            if campo == "BASTIDOR_ITV":
                valor, cambiado = enmascarar_bastidor(valor)
                enmascarados += cambiado
            fila.append(valor)
        filas.append(fila)
    salida = MUESTRA / "dgt" / f"{nombre}_{aaaamm}_muestra.csv"
    escribir_csv(salida, ["NUM_LINEA_ORIGEN"] + [c for c, _, _ in campos], filas)
    transformacion = (f"Muestra aleatoria de {len(filas)} registros de {validos} (semilla {SEMILLA}); "
                      f"ancho fijo a CSV sin transformar valores; bastidor enmascarado por el script en {enmascarados} registros")
    registrar(salida, "DGT. Microdatos de " + nombre + " de vehículos (mensual)", url, ruta_zip,
              len(filas), f"{aaaamm[:4]}-{aaaamm[4:]}", transformacion)
    print(f"{salida.name}: {len(filas)} de {validos} registros ({lineas} líneas); bastidores enmascarados: {enmascarados}")


if __name__ == "__main__":
    campos = leer_diseno()
    for aaaamm in (sys.argv[1:] or MESES):
        for tipo in ("trf", "mat"):
            procesar(tipo, aaaamm, campos)
