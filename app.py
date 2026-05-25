from flask import Flask, render_template
import pyodbc

app = Flask(__name__)

def conectar():
    conexion = pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=localhost;'
        'DATABASE=ArenaMatch;'
        'Trusted_Connection=yes;'
    )
    return conexion

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/jugadores')
def jugadores():

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT nombres, apellidos, nickname, pais FROM Jugador")

    jugadores = cursor.fetchall()

    conexion.close()

    return render_template('jugadores.html', jugadores=jugadores)

@app.route('/equipos')
def equipos():

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT nombre_equipo, juego_principal, estado_equipo FROM Equipo")

    equipos = cursor.fetchall()

    conexion.close()

    return render_template('equipos.html', equipos=equipos)

@app.route('/torneos')
def torneos():

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT nombre_torneo, videojuego, premio_total, estado_torneo
        FROM Torneo
    """)

    torneos = cursor.fetchall()

    conexion.close()

    return render_template('torneos.html', torneos=torneos)

if __name__ == '__main__':
    app.run(debug=True)