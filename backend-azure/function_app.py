import azure.functions as func
import logging
import json
import os
import firebase_admin
from firebase_admin import credentials, firestore

# --- INICIALIZACIÓN DE FIREBASE ---
# Esto se ejecuta solo una vez cuando la "instancia" de la función se inicia.

db = None
try:
    # 1. Lee las credenciales de la variable de entorno que configuramos en Azure (Paso 4)
    cred_json_string = os.environ["FIREBASE_SERVICE_ACCOUNT"]

    # 2. Convierte el string JSON a un diccionario de Python
    cred_dict = json.loads(cred_json_string)

    cred = credentials.Certificate(cred_dict)

    # 3. Evita inicializar la app varias veces (si la instancia ya existe)
    if not firebase_admin._apps:
        firebase_admin.initialize_app(cred)

    db = firestore.client()
    logging.info("Conexión de Firebase inicializada exitosamente.")

except KeyError:
    logging.error("Error: La variable de entorno 'FIREBASE_SERVICE_ACCOUNT' no está configurada.")
except Exception as e:
    logging.error(f"Error al inicializar Firebase: {e}")
# ---------------------------------------------------------

# Define la aplicación de funciones (modelo v2 de Python)
app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

@app.route(route="superstitions") # Esta será la ruta: .../api/superstitions
def get_superstitions(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Procesando solicitud HTTP para /superstitions')

    # Si la conexión a la BD falló en la inicialización, no continuamos.
    if not db:
        return func.HttpResponse(
            json.dumps({"error": "El servicio de base de datos no está disponible."}),
            status_code=503,
            mimetype="application/json"
        )

    try:
        # Referencia a nuestra colección en Firestore
        collection_ref = db.collection('superstitions')

        # --- LÓGICA DE BÚSQUEDA ---
        # Leemos los parámetros de la URL (ej. ?id=... o ?country=...)
        search_id = req.params.get('id')
        search_country = req.params.get('country')

        if search_id:
            # 1. BÚSQUEDA POR ID (Clave primaria)
            logging.info(f"Buscando por ID: {search_id}")
            doc = collection_ref.document(search_id).get()
            if doc.exists:
                # Devuelve un solo objeto JSON
                return func.HttpResponse(json.dumps(doc.to_dict()), mimetype="application/json")
            else:
                return func.HttpResponse(json.dumps({"error": "Documento no encontrado"}), status_code=404, mimetype="application/json")

        elif search_country:
            # 2. BÚSQUEDA POR PAÍS (Columna secundaria)
            logging.info(f"Buscando por País: {search_country}")
            # Firestore distingue mayúsculas/minúsculas. 
            # Para una búsqueda flexible, podrías guardar los países en minúscula.
            query = collection_ref.where('Country', '==', search_country)
            docs = query.stream()

        else:
            # 3. OBTENER TODOS (Sin parámetros)
            logging.info("Obteniendo todos los documentos (límite de 100)")
            # Añadimos un límite para no descargar toda la base de datos
            docs = collection_ref.limit(100).stream()

        # Convertir los documentos (generador 'docs') a una lista de diccionarios
        results = [doc.to_dict() for doc in docs]

        # Devolver la lista como un array JSON
        return func.HttpResponse(json.dumps(results), mimetype="application/json")

    except Exception as e:
        logging.error(f"Error al consultar Firestore: {e}")
        return func.HttpResponse(json.dumps({"error": str(e)}), status_code=500, mimetype="application/json")