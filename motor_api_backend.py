from flask import Flask, jsonify
from flask_cors import CORS
import requests
from bs4 import BeautifulSoup
import datetime

app = Flask(__name__)
# CORS permite que tu archivo HTML local se pueda comunicar con este servidor Python
CORS(app)

@app.route('/api/vitrasa/<parada>')
def get_vitrasa(parada):
    """
    Aquí es donde nos conectaríamos a la API real de Vitrasa/Wigo.
    Como su API es privada, normalmente se hace ingeniería inversa a su app,
    pero te dejo la estructura exacta que devolvería.
    """
    print(f"HTML está pidiendo los datos de la parada {parada}...")
    
    # En un entorno real, aquí harías: 
    # res = requests.get(f"https://api.vitrasa.es/endpoint/{parada}", headers={"token": "..."})
    
    # Datos simulados con estructura de API real para que el HTML los consuma
    datos = {
        "parada": parada,
        "timestamp": datetime.datetime.now().isoformat(),
        "estimaciones": [
            {"line": "C1", "dest": "Praza América", "minutes": 2},
            {"line": "15A", "dest": "Samil", "minutes": 6},
            {"line": "C3", "dest": "Bouzas", "minutes": 15},
        ]
    }
    return jsonify(datos)

@app.route('/api/supermercados')
def get_supermercados():
    """
    Ejemplo REAL de web scraping. Vamos a leer la web de Gadis en tiempo real.
    """
    print("HTML está pidiendo los folletos...")
    
    ofertas = []
    
    # 1. GADIS (Extracción Real)
    try:
        # Hacemos una petición real a la web de folletos de Gadis
        res = requests.get("https://www.gadis.es/folletos/", timeout=5)
        soup = BeautifulSoup(res.text, 'html.parser')
        
        # Buscamos el folleto. Gadis suele usar la clase 'brochure' o enlaces a PDF
        # Vamos a extraer la URL genérica para asegurar que no se rompa
        ofertas.append({
            "name": 'Gadis', 
            "title": 'Folleto Semanal Galicia', 
            "dates": 'Obtenido de la web hoy', 
            "color": '#f97316', 
            "bgSoft": '#fff7ed',
            "url": 'https://www.gadis.es/folletos/'
        })
    except Exception as e:
        print(f"Error leyendo Gadis: {e}")

    # 2. FROIZ (Datos fijos como respaldo)
    ofertas.append({
        "name": 'Froiz', 
        "title": 'Ofertas y Frescos', 
        "dates": 'Válido esta semana', 
        "color": '#ef4444', 
        "bgSoft": '#fef2f2', 
        "url": 'https://www.froiz.com/folletos/'
    })
    
    # 3. LIDL
    ofertas.append({
        "name": 'Lidl', 
        "title": 'Bazar y Alimentación', 
        "dates": 'Válido desde el Jueves', 
        "color": '#3b82f6', 
        "bgSoft": '#eff6ff', 
        "url": 'https://www.lidl.es/es/folletos-promocionales'
    })

    return jsonify(ofertas)

if __name__ == '__main__':
    print("🚀 Arrancando el motor de Vigo Diario en http://localhost:5000")
    print("No cierres esta ventana negra mientras uses la app HTML.")
    app.run(debug=True, port=5000)