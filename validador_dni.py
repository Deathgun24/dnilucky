import requests
import time
import csv
import os

# Configuración
# Reemplaza con tu token de ApisPeru
TOKEN = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJlbWFpbCI6Im1pZ3VlbGFuZ2VsZ3V6bWFuaHVhbWFuNEBnbWFpbC5jb20ifQ.mVumiO3Dp2Km9U8CjMFqOhSfPOSsOTYgNjZZEy3M-EQ"
ARCHIVO_ENTRADA = "dnis.csv"  # Archivo con los DNIs a validar (uno por línea)
ARCHIVO_SALIDA = "resultados.csv"
TIEMPO_ESPERA = 1  # Segundos entre consultas (para no saturar la API)


def consultar_dni(dni):
    url = f"https://dniruc.apisperu.com/api/v1/dni/{dni}?token={TOKEN}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return {
                'dni': dni,
                'nombres': data.get('nombres', ''),
                'apellidoPaterno': data.get('apellidoPaterno', ''),
                'apellidoMaterno': data.get('apellidoMaterno', ''),
                'codVerifica': data.get('codVerifica', ''),
                'error': ''
            }
        else:
            return {
                'dni': dni,
                'nombres': '',
                'apellidoPaterno': '',
                'apellidoMaterno': '',
                'codVerifica': '',
                'error': f"Error {response.status_code}"
            }
    except Exception as e:
        return {
            'dni': dni,
            'nombres': '',
            'apellidoPaterno': '',
            'apellidoMaterno': '',
            'codVerifica': '',
            'error': str(e)
        }


def main():
    # Leer DNIs del archivo de entrada
    with open(ARCHIVO_ENTRADA, mode='r', encoding='utf-8-sig') as file:
        dnis = [line.strip() for line in file if line.strip()]

    # Procesar DNIs
    resultados = []
    for i, dni in enumerate(dnis, 1):
        print(f"Procesando {i}/{len(dnis)}: DNI {dni}")
        resultado = consultar_dni(dni)
        resultados.append(resultado)
        time.sleep(TIEMPO_ESPERA)  # Esperar para no saturar la API

    # Guardar resultados
    with open(ARCHIVO_SALIDA, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=[
            'dni', 'nombres', 'apellidoPaterno', 'apellidoMaterno', 'codVerifica', 'error'
        ])
        writer.writeheader()
        writer.writerows(resultados)

    print(f"Proceso completado. Resultados guardados en {ARCHIVO_SALIDA}")


if __name__ == "__main__":
    main()
