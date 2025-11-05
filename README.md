# 🚀 Proyecto: Aplicación Web Serverless de Supersticiones

Aplicación web **serverless** completa que consume un dataset de supersticiones culturales. El proyecto demuestra la integración de múltiples servicios en la nube para el frontend, el backend y la base de datos, siguiendo los requisitos de un stack tecnológico moderno.

---

## 🏛️ Arquitectura Tecnológica

Este proyecto está **100% en la nube** y no depende de servidores tradicionales.

* **Frontend:** HTML5, CSS3, JavaScript (Vanilla JS)
* **Hosting Frontend:** Firebase Hosting
* **Backend (API):** Azure Functions (Python 3.10)
* **Base de Datos:** Google Cloud Firestore (NoSQL)

### 🔄 Flujo de Datos

1. El usuario accede a la URL de Firebase Hosting.
2. El archivo `index.html` (JavaScript) realiza una solicitud `fetch` a la API de Azure Functions.
3. La Azure Function (Python) recibe la solicitud, se conecta de forma segura a Firestore y consulta los datos.
4. Firestore devuelve los documentos a la función de Azure.
5. La Azure Function envía los datos como JSON al frontend.
6. El JavaScript del frontend recibe el JSON y renderiza las tarjetas (cards) en el HTML.

---

## ✨ Características

* **Visualización de Datos:** Carga y muestra las supersticiones en una interfaz de tarjetas limpia.
* **Búsqueda General:** Obtiene los primeros 100 registros de la base de datos.
* **Búsqueda por País:** Filtra los registros por el nombre del país (columna secundaria).
* **Búsqueda por ID:** Obtiene un registro específico usando su ID único (clave primaria).
* **Totalmente Serverless:** Costos de infraestructura basados puramente en el consumo (cero costos si no hay tráfico).
* **Seguridad CORS:** La API en Azure está configurada para aceptar solicitudes únicamente desde el dominio de Firebase Hosting.

---

## 🌐 Enlaces del Proyecto

* **Frontend (Aplicación Web):**
  https://proyecto-supersticiones.web.app

* **Backend (API Endpoint):**
  [https://poli-doceker-final-c7bcdydmfsahd0hw.westus3-01.azurewebsites.net/api/superstitions](https://poli-doceker-final-c7bcdydmfsahd0hw.westus3-01.azurewebsites.net/api/superstitions)

* **Superstitions Dataset:**
  [https://www.kaggle.com/datasets/shayanzk/cultural-superstitions-dataset](https://www.kaggle.com/datasets/shayanzk/cultural-superstitions-dataset)

---

## 🛠️ Resumen del Proceso de Construcción

1. **Limpieza de Datos:**
   Procesamiento del archivo `Cultural_Superstitions.csv` con Python (`pandas`) para eliminar duplicados, rellenar valores nulos y añadir una columna `unique_id` (UUID) usada como clave primaria.

2. **Configuración de Firestore:**
   Creación de una instancia de Firestore en un proyecto de Google Firebase.

3. **Carga de Datos:**
   Ejecución del script `upload_to_firestore.py` con credenciales de servicio de Firebase para subir los 320 registros limpios a la colección `superstitions`.

4. **Configuración de Azure Functions:**

   * Creación de una Function App (Python 3.10, Plan de Consumo).
   * Almacenamiento seguro de la clave de servicio de Firebase en variables de entorno (`FIREBASE_SERVICE_ACCOUNT`).
   * Configuración de CORS para permitir solicitudes únicamente desde la URL de Firebase Hosting.

5. **Desarrollo del Backend:**
   Implementación del código `function_app.py` con tres rutas lógicas: obtener todos, buscar por ID y buscar por país.

6. **Desarrollo del Frontend:**
   Creación del archivo `index.html` con HTML/CSS/JS para consumir la API de Azure.

7. **Despliegue del Frontend:**
   Uso de `firebase-tools` (CLI) para desplegar la carpeta `public` en Firebase Hosting.

---

## 📄 Documentación de la API

La API desplegada en Azure Functions responde a las siguientes solicitudes **GET**:

### 1. Obtener todos los registros (límite 100)

```http
GET https://poli-doceker-final-c7bcdydmfsahd0hw.westus3-01.azurewebsites.net/api/superstitions
```

### 2. Buscar por ID Único (clave primaria)

```http
GET https://poli-doceker-final-c7bcdydmfsahd0hw.westus3-01.azurewebsites.net/api/superstitions?id={unique_id}
```

### 3. Buscar por País (columna secundaria)

```http
GET https://poli-doceker-final-c7bcdydmfsahd0hw.westus3-01.azurewebsites.net/api/superstitions?country={nombre_del_pais}
```

---

## 📚 Licencia

Este proyecto se publica bajo la licencia **MIT**, lo que permite su uso, modificación y distribución con fines educativos o personales.

---

## 👨‍💻 Autor

Desarrollado por Yeison Osorio.
Proyecto académico para la asignatura **Contenerización y Arquitecturas Serverless**.
