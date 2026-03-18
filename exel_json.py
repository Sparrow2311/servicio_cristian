import pandas as pd
import json
import os

def excel_a_json(ruta_excel, ruta_salida_json):
    try:
        # Leer el Excel (soporta múltiples hojas, toma la primera)
        df = pd.read_excel(ruta_excel)

        # Normalizar nombres de columnas (lowercase y sin espacios)
        df.columns = [col.strip().lower() for col in df.columns]

        data_json = []

        for _, fila in df.iterrows():
            registro = {}

            # Convertir toda la fila a diccionario
            for col in df.columns:
                valor = fila[col]

                # Manejo de valores nulos
                if pd.isna(valor):
                    valor = "NA"

                registro[col] = valor

            # 🔑 Asegurar llaves obligatorias
            if "alumno" not in registro:
                registro["alumno"] = "NA"

            if "edad" not in registro:
                registro["edad"] = "NA"

            data_json.append(registro)

        # Guardar JSON
        with open(ruta_salida_json, "w", encoding="utf-8") as f:
            json.dump(data_json, f, indent=4, ensure_ascii=False)

        print(f"✅ JSON generado correctamente en: {ruta_salida_json}")

    except Exception as e:
        print(f"❌ Error: {e}")


# 🔥 Ejecución
if __name__ == "__main__":
    ruta_excel = "archivo.xlsx"   # <-- tu archivo
    ruta_json = "salida.json"

    excel_a_json(ruta_excel, ruta_json)