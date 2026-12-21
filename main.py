# Esto instalará fastapi y uvicorn y todas las dependencias necesarias para correrlo
# pip install "fastapi[all]" 

#Importamos la clase FastAPI desde el paquete fastapi
from fastapi import FastAPI

#Creamos una variable y llamamos una clase FastAPI para crear nuestra app
app = FastAPI()

#Estamos creando un endpoint, que es una ruta a la cual podremos hacer una petición HTTP, en este caso una petición GET a la ruta raíz "/"
@app.get("/")

#Crearemos una función asincrona que nos devolverá un mensaje de bienvenida
async def root():
    return "¡Hola FastAPI! ¿Qué tal?"

#Ahora crearé otro endpoint, que será una ruta a la cual será url curso
@app.get("/curso/")
#Crearemos otra función asincrona que nos devolverá el link de la URL en formato JSON
async def link_curso():
    return {"link": "https://youtu.be/_y9qQZXE24A?si=6LIgzjlqe-tY0qlv"}

#Links para generar documentación de la API
# http://127.0.0.1:8000/redoc Redocly
# http://127.0.0.1:8000/docs Swagger UI