"""Seguridad Social: afiliados medios mensuales por provincia (todos los regímenes, ambos sexos).

Uso:  python src/descarga/seguridad_social_afiliacion.py
Fuente: estadísticas de la Seguridad Social (PX-Web), tabla «03m. Por sexo, provincia
y régimen» de «Afiliados en alta laboral > Afiliados medios». El fichero PC-Axis trae
periodo x provincia x régimen x sexo; aquí se conserva el total de regímenes y sexos.
"""
import itertools
import re

from comun import BRUTO, MUESTRA, descargar, escribir_csv, registrar

URL = ("https://w6.seg-social.es/PXWeb/Resources/PX/Databases/Afiliados%20en%20alta%20laboral/"
       "Afiliados%20Medios/03m.%20Por%20sexo,%20provincia%20y%20regimen.px")
REGIMEN = "TODOS LOS REGÍMENES"
SEXO = "Total Sexo"


def leer_px(ruta):
    with open(ruta, "rb") as f:
        crudo = f.read()
    corte = crudo.find(b"DATA=")
    cabecera = crudo[:corte].decode("iso-8859-15")
    datos = crudo[corte + 5:].decode("ascii", errors="replace").replace(";", " ").split()

    def lista(clave):
        m = re.search(r"(?m)^" + re.escape(clave) + r"=(.*?);", cabecera, flags=re.S)
        return re.findall(r'"([^"]*)"', m.group(1))

    dimensiones = lista("STUB") + lista("HEADING")
    valores = {d: lista(f'VALUES("{d}")') for d in dimensiones}
    assert len(datos) == len(list(itertools.product(*[valores[d] for d in dimensiones])))
    return dimensiones, valores, datos


if __name__ == "__main__":
    ruta = descargar(URL, BRUTO / "seguridad_social" / "afiliados_medios_03m.px")
    dimensiones, valores, datos = leer_px(ruta)
    assert dimensiones == ["Periodo", "Provincia", "Regímenes", "Sexo"], dimensiones
    filas = []
    for celda, (periodo, provincia, regimen, sexo) in zip(datos, itertools.product(*[valores[d] for d in dimensiones])):
        if regimen != REGIMEN or sexo != SEXO:
            continue
        if provincia == "Total Nacional":
            codigo, nombre = "00", provincia
        else:
            codigo, nombre = provincia.split(". ", 1)
            codigo = codigo.zfill(2)
        mes = f"{periodo[:4]}-{periodo[4:]}"
        filas.append([mes + "-01", mes, codigo, nombre, celda.strip('"')])
    salida = MUESTRA / "seguridad_social" / "afiliacion_media_provincias.csv"
    escribir_csv(salida, ["fecha", "periodo", "cod_provincia", "provincia", "afiliados_medios"], filas)
    registrar(salida, "Seguridad Social. Afiliados en alta laboral: afiliados medios por sexo, provincia y régimen (PX-Web)",
              URL, ruta, len(filas), f"{filas[0][1]} a {filas[-1][1]}",
              "Total de regímenes y de sexos; periodo x provincia en formato largo; valores sin transformar")
    print(f"{salida.name}: {len(filas)} filas, {filas[0][1]} a {filas[-1][1]}, {len(valores['Provincia'])} territorios")
