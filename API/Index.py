import os
from flask import Flask, request, jsonify
import google.generativeai as genai

app = Flask(__name__)
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')

@app.route('/api/pregunta', methods=['POST'])
def chat():
    data = request.json
    pregunta = data.get("pregunta", "Hola")
    # Instrucción para que Gemini responda corto (ahorra RAM en ESP32)
    prompt = f"Responde de forma muy breve (máximo 15 palabras): {pregunta}"
    response = model.generate_content(prompt)
    return jsonify({"respuesta": response.text})