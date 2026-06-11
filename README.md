# Taller 4: Chat IA Local con Base de Datos Documental 

Este proyecto es una aplicación de chat con inteligencia artificial que se ejecuta de manera 100% local, garantizando la privacidad de los datos y el funcionamiento sin conexión a internet. 

Desarrollado para el Taller 4 de Bases de Datos Documentales por el **Grupo 5**.

## Tecnologías Utilizadas

* **Backend:** Python + FastAPI
* **Base de Datos:** RethinkDB (Base de datos documental para persistencia)
* **Inteligencia Artificial:** Ollama (Modelo `phi3` ejecutado localmente)
* **Frontend:** HTML, CSS, JavaScript (Vanilla)
* **Comunicación en Tiempo Real:** Server-Sent Events (SSE)

##  Características Principales

1. **Ejecución Local:** El modelo `phi3` funciona completamente en la máquina local mediante Ollama, sin depender de APIs externas (OpenAI, Claude, etc.).
2. **Persistencia de Datos:** Todo el historial de mensajes (rol, contenido, timestamp) se almacena en **RethinkDB**. Al recargar la página, el historial se recupera intacto y en orden cronológico.
3. **Memoria Conversacional:** El backend recupera el contexto de la base de datos y se lo entrega a la IA, permitiéndole entender referencias a mensajes anteriores.
4. **Streaming (SSE):** Las respuestas de la IA se transmiten al frontend token por token en tiempo real, mejorando la experiencia visual del usuario.
5. **Interfaz Diferenciada:** Diseño responsivo que diferencia visualmente los mensajes del usuario de los de la IA, e incluye un indicador de carga mientras la IA procesa el contexto.

##  Instrucciones de Instalación y Ejecución

Para evaluar este proyecto, se deben ejecutar 3 servicios en simultáneo:

### 1. Iniciar la Base de Datos (RethinkDB)
1. Descargar e iniciar `rethinkdb.exe`.
2. Acceder al panel de control en `http://localhost:8080`.
3. Crear una base de datos llamada `taller4` y una tabla llamada `mensajes`.

### 2. Iniciar el Modelo de IA (Ollama)
1. Instalar Ollama.
2. Abrir una terminal y ejecutar:
   ```bash
   ollama run phi3
   ```
### 3. Iniciar el backend
1. Instalar las dependencias de Python:
    ```bash 
    pip install fastapi uvicorn rethinkdb httpx sse-starlette
    ```
2. Ejecutar el servidor:
    ```bash 
    uvicorn main:app --reload
    ```
3. Abrir el navegador en http://localhost:8000 para utilizar el chat.
