from flask import Flask, request
import sqlite3

app = Flask(__name__)
def crear_base_datos():
    conexion = sqlite3.connect('biohacker.db')
    cursor = conexion.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS Registro_Diario (id_registro INTEGER PRIMARY KEY AUTOINCREMENT, fecha TEXT NOT NULL, horas_sueno REAL NOT NULL, nivel_estres INTEGER NOT NULL)")
    conexion.commit()
    conexion.close()

@app.route('/guardar', methods=['POST'])
def guardar():
    fecha = request.form['fecha']
    sueno = request.form['horas_sueno']
    estres = request.form['nivel_estres']

    conexion = sqlite3.connect('biohacker.db')
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO Registro_Diario (fecha, horas_sueno, nivel_estres) VALUES (?, ?, ?)", (fecha, sueno, estres))
    conexion.commit()
    conexion.close()

    return "<h1>¡Datos Guardados! ✅</h1> <p>Fecha: " + fecha + " | Sueno: " + sueno + " hrs | Estres: " + estres + "</p>"

if __name__ == '__main__':
    crear_base_datos()
    app.run(debug=True, port=5000)