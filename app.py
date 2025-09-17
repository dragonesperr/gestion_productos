from flask import Flask, jsonify, request

app = Flask(__name__)

# ---- Datos simulados en memoria ----
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 5500},
    {"id": 2, "nombre": "Mouse", "precio": 150},
    {"id": 3, "nombre": "Teclado", "precio": 250}
]

# ---- Ruta raíz ----
@app.route('/')
def index():
    return "Bienvenido al sistema de productos."

# ---- Información de la app ----
@app.route('/acerca')
def acerca():
    return jsonify({
        "aplicacion": "Gestión de Productos",
        "version": 1.0,
        "autor": "JHON CRISTIAN CANAVIRI ROJAS"
    })

# ---- GET: Obtener todos los productos ----
@app.route('/productos', methods=['GET'])
def obtener_productos():
    return jsonify(productos)

# ---- GET: Obtener un solo producto por id ----
@app.route('/productos/<int:producto_id>', methods=['GET'])
def obtener_producto_por_id(producto_id):
    for p in productos:
        if p["id"] == producto_id:
            return jsonify(p)
    return jsonify({"error": "Producto no encontrado"}), 404

# ---- POST: Agregar un nuevo producto ----
@app.route('/productos', methods=['POST'])
def agregar_producto():
    nuevo = request.get_json()

    if not nuevo or 'nombre' not in nuevo or 'precio' not in nuevo:
        return jsonify({"error": "Faltan campos: nombre y precio"}), 400

    nuevo_id = max([p["id"] for p in productos], default=0) + 1
    producto = {
        "id": nuevo_id,
        "nombre": nuevo["nombre"],
        "precio": nuevo["precio"]
    }
    productos.append(producto)

    return jsonify({"mensaje": f"Producto '{producto['nombre']}' agregado con ID {producto['id']}."}), 201

# DELETE /productos/<int:id> -> elimina si existe; si no, error según enunciado
@app.route('/productos/<int:producto_id>', methods=['DELETE'])
def eliminar_producto(producto_id):
    for p in productos:
        if p["id"] == producto_id:
            productos.remove(p)
            return jsonify({"mensaje": "Producto eliminado correctamente"}), 200
    return jsonify({"error": "Producto no encontrado"}), 404


if __name__ == "__main__":
    app.run(debug=True)
