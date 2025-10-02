# SISTEMA EXPERTO: RECOMENDACIÓN DE LIBROS

> Sistema backend ligero en Flask que recomienda libros aplicando reglas de filtrado sobre una base de conocimiento en formato JSON.

## Índice
- [SISTEMA EXPERTO: RECOMENDACIÓN DE LIBROS](#sistema-experto-recomendación-de-libros)
  - [Índice](#índice)
  - [Descripción](#descripción)
  - [Arquitectura](#arquitectura)
  - [Base de conocimiento](#base-de-conocimiento)
    - [Ambientes de lectura](#ambientes-de-lectura)
    - [Géneros literarios](#géneros-literarios)
    - [Estados de ánimo / Tono](#estados-de-ánimo--tono)
    - [Décadas de publicación](#décadas-de-publicación)
    - [Popularidad](#popularidad)
    - [Ejemplo de entrada de libro](#ejemplo-de-entrada-de-libro)
  - [Instalación (local)](#instalación-local)

## Descripción
El sistema recibe criterios de búsqueda (arrays y valores numéricos) y devuelve una lista de descripciones de libros que cumplen TODAS las reglas aplicables. Los filtros se aplican de forma secuencial (ubicación → género → estado de ánimo → década → popularidad). Si no se envía un criterio, ese filtro se omite.

## Arquitectura
```
app.py                 # Inicializa Flask, carga CORS y registra el blueprint
src/
     service.py           # Define el endpoint /recommend
     book_recommendation.py  # Motor de inferencia y funciones de filtrado
     knowledge_base/
          books.json         # Base de conocimiento (lista de libros)
Dockerfile             # Imagen de producción con gunicorn
requirements.txt       # Dependencias
```

## Base de conocimiento
Cada libro contiene metadatos en la clave `props` y una respuesta (descripción / recomendación) en `response`.

### Ambientes de lectura
Representan los contextos o lugares donde la persona desea o planea leer; esto permite afinar recomendaciones según concentración o movilidad.

Ejemplos:
- "Casa"
- "Biblioteca"
- "Cafetería"
- "Parque"
- "Transporte"
- "Oficina"

Cada libro en `books.json` puede incluir uno o varios ambientes en el array `location`.

### Géneros literarios
- **Aventura**: Viajes, exploración y desafío.
- **Drama**: Conflictos humanos y profundidad emocional.
- **Ciencia Ficción**: Especulación sobre ciencia, tecnología o futuros posibles.
- **Fantasía**: Elementos mágicos o mundos imaginarios.
- **Terror**: Suspenso y tensión psicológica o sobrenatural.
- **Romance**: Relaciones afectivas y desarrollo emocional.
- **Comedia**: Ligereza y situaciones humorísticas.

### Estados de ánimo / Tono
Reflejan la experiencia emocional que el lector puede buscar.
- **Intensa**: Alta carga emocional o ritmo acelerado.
- **Intrigante**: Misterio y curiosidad sostenida.
- **Melancólica**: Nostalgia, reflexión y sensibilidad.
- **Inspiradora**: Motivación y superación.
- **Romántica**: Foco sentimental y vínculos afectivos.
- **Reflexiva**: Invita a pensar o cuestionar.

### Décadas de publicación
Se filtra por decade start: si envías `[1990, 2010]` se buscarán libros con año dentro de `[1990..1999]` y `[2010..2019]`.

### Popularidad
Escala (entera) de 1 a 10. Si se envía un valor `p`, se considera el rango `[p, p+1)`.

### Ejemplo de entrada de libro
```jsonc
{
     "response": "Un viaje emotivo por mundos desconocidos.",
     "props": {
         "location": ["Cafetería", "Transporte"],
          "genre": ["Aventura", "Drama"],
          "mood": ["Inspiradora"],
          "year": 2005,
          "popularity": 7
     }
}
```

## Instalación (local)
1. Clonar el repositorio:
      ```bash
      git clone <URL_DEL_REPO>
      cd backend_library_system
      ```
2. Crear entorno virtual:
      ```bash
      python -m venv venv
      # Linux / macOS
      source venv/bin/activate
      # Windows (PowerShell)
      venv\Scripts\activate
      ```
3. Instalar dependencias:
      ```bash
      pip install --upgrade pip
      pip install -r requirements.txt
      ```

4. Ejecutar (desarrollo):
      ```bash
      py app.py
      flask --app app run --debug
      ```
