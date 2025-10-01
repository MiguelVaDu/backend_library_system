from flask import Blueprint, request, jsonify
from .book_recommendation import inference_engine

recommends = Blueprint('recommends', __name__)

@recommends.route('/recommend', methods=['POST'])
def get_recommendations():
    try:
        # Obtener parámetros del request
        params = request.json
        
        # Validar que se enviaron parámetros
        if not params:
            return jsonify({
                "error": "No se proporcionaron parámetros",
                "message": "Es necesario enviar criterios de búsqueda en el cuerpo de la solicitud"
            }), 400
        
        # Obtener recomendaciones
        recommendations = inference_engine(params)
        
        # Preparar respuesta
        if recommendations:
            return jsonify({
                "success": True,
                "count": len(recommendations),
                "books": recommendations
            })
        else:
            return jsonify({
                "success": True,
                "count": 0,
                "books": [],
                "message": "No se encontraron libros que coincidan con los criterios especificados."
            })
            
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e),
            "message": "Error interno del servidor al procesar la solicitud"
        }), 500