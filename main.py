from fastapi import FastAPI
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel
from rethinkdb import r
import httpx
import json
from datetime import datetime

app = FastAPI()

conn = r.connect(host='localhost', port=28015, db='taller4')

class MensajeUsuario(BaseModel):
    mensaje: str

@app.get("/")
def leer_interfaz():
    return FileResponse("templates/index.html")

@app.get("/historial")
def obtener_historial():
    mensajes = list(r.table("mensajes").order_by("fecha_hora").run(conn))
    return mensajes

@app.post("/chat")
async def enviar_mensaje(datos: MensajeUsuario):
    fecha_actual = datetime.now().isoformat()
    
    r.table("mensajes").insert({
        "rol": "user",
        "contenido": datos.mensaje,
        "fecha_hora": fecha_actual
    }).run(conn)

    # con esto se obtiene el contexto pa darle info a la ia
    historial = list(r.table("mensajes").order_by(r.desc("fecha_hora")).limit(6).run(conn))
    historial.reverse() # aqui se vuelve al orden cronologico
    
    mensajes_ollama = [{"role": "system", "content": "Eres un asistente útil y experto. "
    "Responde siempre de forma breve, directa y usando solo datos reales. "
    "No te desvíes del tema. "
    "NUNCA menciones que eres una IA, ni des excusas sobre tus fechas de cortes de conocimiento. "
    "Si te piden una cifra, da un valor estimado aclarando que es una estimación. "
    "Si no sabes algo, di que no lo sabes. "
    "Siempre responde en español."
    "Responde la pregunta del usuario con la menor cantidad de palabras posibles y LUEGO DETENTE."
    " NUNCA agregues instrucciones extra, ni cambies de tema, ni hagas preguntas de vuelta."}]
    for msg in historial:
        mensajes_ollama.append({"role": msg["rol"], "content": msg["contenido"]})

    # 3. con esto conecto con ollama y envio el fragmento en tiempo real
    async def generar_respuesta():
        respuesta_completa = ""
        
        async with httpx.AsyncClient(timeout=None) as client:
            async with client.stream("POST", "http://localhost:11434/api/chat", json={
                "model": "phi3",
                "messages": mensajes_ollama,
                "options": {
                    "temperature": 0.0
                }
            }) as response:
                async for chunk in response.aiter_lines():
                    if chunk:
                        datos_chunk = json.loads(chunk)
                        token = datos_chunk.get("message", {}).get("content", "")
                        respuesta_completa += token
                        
                        yield f"data: {token}\n\n"
        
        # 4. Al terminar de generar la respuesta, guardarla en la BD
        r.table("mensajes").insert({
            "rol": "assistant",
            "contenido": respuesta_completa,
            "fecha_hora": datetime.now().isoformat()
        }).run(conn)

    return StreamingResponse(generar_respuesta(), media_type="text/event-stream")