from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def conectar():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/equipos', methods=['GET'])
def listar():
    conn = conectar()
    datos = conn.execute('SELECT * FROM equipos').fetchall()
    conn.close()
    return jsonify([dict(x) for x in datos])

@app.route('/equipos', methods=['POST'])
def crear():
    d = request.json
    conn = conectar()
    conn.execute('INSERT INTO equipos(tipo_equipo,marca,numero_serie,estado_operativo) VALUES(?,?,?,?)',
                 (d['tipo_equipo'],d['marca'],d['numero_serie'],d['estado_operativo']))
    conn.commit()
    conn.close()
    return jsonify({'mensaje':'registrado'})

@app.route('/equipos/<int:id>', methods=['PUT'])
def actualizar(id):
    d = request.json
    conn = conectar()
    conn.execute('UPDATE equipos SET tipo_equipo=?, marca=?, numero_serie=?, estado_operativo=? WHERE id=?',
                 (d['tipo_equipo'],d['marca'],d['numero_serie'],d['estado_operativo'],id))
    conn.commit()
    conn.close()
    return jsonify({'mensaje':'actualizado'})

@app.route('/equipos/<int:id>', methods=['DELETE'])
def eliminar(id):
    conn = conectar()
    conn.execute('DELETE FROM equipos WHERE id=?',(id,))
    conn.commit()
    conn.close()
    return jsonify({'mensaje':'eliminado'})

if __name__ == '__main__':
    app.run(debug=True)
