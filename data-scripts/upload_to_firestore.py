import pandas as pd
import firebase_admin
from firebase_admin import credentials, firestore
import logging
import os

# --- Configuración ---
# Asegúrate que estos archivos estén en la misma carpeta que el script
CERT_PATH = "proyecto-supersticiones-firebase-adminsdk-fbsvc-3bf4fdd472.json"
CSV_PATH = "Cultural_Superstitions_Cleaned.csv"
COLLECTION_NAME = "superstitions"  # Nombre de la colección en Firestore
# ---------------------

# Configuración de logging para ver el progreso
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
log = logging.getLogger(__name__)

# Verificar que los archivos necesarios existen
if not os.path.exists(CERT_PATH):
    log.error(f"Error: No se encontró el archivo de credenciales: {CERT_PATH}")
    log.error("Por favor, descarga la clave de servicio de Firebase y guárdala en esta carpeta.")
    exit()

if not os.path.exists(CSV_PATH):
    log.error(f"Error: No se encontró el archivo CSV limpio: {CSV_PATH}")
    log.error("Por favor, ejecuta el script de limpieza primero.")
    exit()

try:
    # 1. Inicializar Firebase
    log.info(f"Inicializando Firebase con la clave: {CERT_PATH}")
    cred = credentials.Certificate(CERT_PATH)
    firebase_admin.initialize_app(cred)
    db = firestore.client()
    log.info("Conexión con Firestore establecida.")

    # 2. Leer el CSV limpio
    log.info(f"Leyendo archivo CSV: {CSV_PATH}")
    df = pd.read_csv(CSV_PATH)

    # 3. Preparar el 'batch' para subir datos
    batch = db.batch()
    collection_ref = db.collection(COLLECTION_NAME)
    log.info(f"Iniciando carga de {len(df)} documentos a la colección '{COLLECTION_NAME}'...")

    count = 0
    for index, row in df.iterrows():
        # Usamos el 'unique_id' que generamos como ID del documento
        doc_id = row['unique_id']
        doc_ref = collection_ref.document(doc_id)

        # Convertir fila a diccionario
        data = row.to_dict()

        # Limpiar datos (Firestore no acepta NaN de pandas)
        data_cleaned = {}
        for key, value in data.items():
            if pd.notna(value):
                data_cleaned[key] = value

        # Añadir al batch
        batch.set(doc_ref, data_cleaned)
        count += 1

        # Firebase recomienda hacer commit de batches de 500 en 500
        if (index + 1) % 499 == 0:
            log.info(f"Enviando batch... (documentos {index + 1}/{len(df)})")
            batch.commit()
            batch = db.batch() # Iniciar un nuevo batch

    # 4. Enviar el batch final (los restantes)
    if count > 0:
        log.info("Enviando batch final...")
        batch.commit()

    log.info(f"--- ¡CARGA COMPLETADA! ---")
    log.info(f"Se subieron {len(df)} documentos a la colección '{COLLECTION_NAME}'.")

except Exception as e:
    log.error(f"Ocurrió un error inesperado durante la carga: {e}")