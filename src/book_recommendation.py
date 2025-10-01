import json
import os

# Ruta robusta basada en la ubicación de este archivo (evita problemas de CWD)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOOKS_JSON_PATH = os.path.join(BASE_DIR, 'knowledge_base', 'books.json')

# Cargo la base de conocimiento
def load_knowledge_base():
    with open(BOOKS_JSON_PATH, 'r', encoding='utf-8') as file:
        return json.load(file)
    
# Reglas de inferencia CORREGIDAS
def filtered_books_by_location(location, books):
    if not location:
        return books
    filtered_books = []
    for book in books:
        if any(l in book['props']['location'] for l in location):
            filtered_books.append(book)
    return filtered_books

def filtered_books_by_genre(genre, books):
    if not genre:
        return books
    filtered_books = []
    for book in books:
        if any(g in book['props']['genre'] for g in genre):
            filtered_books.append(book)
    return filtered_books

def filtered_books_by_mood(mood, books):
    if not mood:
        return books
    filtered_books = []
    for book in books:
        if any(m in book['props']['mood'] for m in mood):
            filtered_books.append(book)
    return filtered_books

def filtered_books_by_year(year, books):
    if not year:
        return books
    filtered_books = []
    for book in books:
        # CORREGIDO: usando 'and' en lugar de '&'
        if any(book['props']['year'] >= y and book['props']['year'] < (y + 10) for y in year):
            filtered_books.append(book)
    return filtered_books

def filtered_books_by_popularity(popularity, books):
    if not popularity:
        return books
    filtered_books = []
    for book in books:
        if book['props']['popularity'] >= popularity and book['props']['popularity'] < (popularity + 1):
            filtered_books.append(book)
    return filtered_books

# Motor de inferencia
def inference_engine(params):
    books = load_knowledge_base()
    
    # Valores por defecto para evitar None
    location = params.get('location', [])
    genre = params.get('genre', [])
    mood = params.get('mood', [])
    year = params.get('year', [])
    popularity = params.get('popularity')
    
    # Aplicar filtros secuencialmente
    filtered_books = filtered_books_by_location(location, books)
    filtered_books = filtered_books_by_genre(genre, filtered_books)
    filtered_books = filtered_books_by_mood(mood, filtered_books)
    filtered_books = filtered_books_by_year(year, filtered_books)
    
    # Filtro de popularidad opcional
    if popularity is not None:
        filtered_books = filtered_books_by_popularity(popularity, filtered_books)
        
    response = [book['response'] for book in filtered_books]
    
    return response




