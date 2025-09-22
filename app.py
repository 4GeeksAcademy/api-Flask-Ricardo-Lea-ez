from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

# Almacenamiento en memoria para las tareas
todos = [
    {"done": True, "label": "Sample Todo 1"},
    {"done": False, "label": "Sample Todo 2"}
]

@app.route('/')
def index():
    """Página principal con interfaz para interactuar con la API"""
    return render_template('index.html')

@app.route('/todos', methods=['GET'])
def get_todos():
    """Endpoint para obtener todas las tareas"""
    return jsonify(todos)

@app.route('/todos', methods=['POST'])
def add_todo():
    """Endpoint para agregar una nueva tarea"""
    if not request.is_json:
        return jsonify({"error": "Request must be JSON"}), 400
    
    data = request.get_json()
    
    if 'done' not in data or 'label' not in data:
        return jsonify({"error": "Missing required fields: 'done' and 'label' are required"}), 400
    
    new_todo = {
        "done": data['done'],
        "label": data['label']
    }
    
    todos.append(new_todo)
    
    return jsonify(todos), 201

@app.route('/todos/<int:position>', methods=['DELETE'])
def delete_todo(position):
    """Endpoint para eliminar una tarea por su posición"""
    if position < 0 or position >= len(todos):
        return jsonify({"error": "Invalid position"}), 404
    
    del todos[position]
    
    return jsonify(todos)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)