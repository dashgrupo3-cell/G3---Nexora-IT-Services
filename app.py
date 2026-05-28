from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import mysql.connector
from mysql.connector import Error
from datetime import datetime
import os

# ── Database connection ──────────────────────────────────────────────────────

def get_db():
    """Create and return a new database connection."""
    try:
        mydb = mysql.connector.connect(
            host="localhost",
            user="flask",
            password="P@ssw0rd!",
            database="flask"
        )
        return mydb
    except Error as e:
        print(f"[DB ERROR] {e}")
        return None


# ── App setup ────────────────────────────────────────────────────────────────

app = Flask(__name__)
app.secret_key = 'nexora_secret_key_2024_change_in_prod'


# ── Routes ───────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    """Landing page with hero, services preview and success cases teaser."""
    # Fetch latest 3 reviews approved
    reviews = []
    mydb = get_db()
    if mydb:
        try:
            mycursor = mydb.cursor(dictionary=True)
            mycursor.execute(
                "SELECT nombre, empresa, valoracion, comentario FROM resenas "
                "WHERE aprobada = 1 ORDER BY id DESC LIMIT 3"
            )
            reviews = mycursor.fetchall()
        except Error as e:
            print(f"[DB ERROR] {e}")
        finally:
            mydb.close()
    return render_template('index.html', reviews=reviews)


@app.route('/servicios')
def servicios():
    """Full services catalogue page."""
    return render_template('servicios.html')


@app.route('/casos-exito')
def casos_exito():
    """Success cases / case studies page."""
    return render_template('casos_exito.html')


@app.route('/cita', methods=['GET', 'POST'])
def cita():
    """Book a service presentation appointment."""
    if request.method == 'POST':
        nombre    = request.form.get('nombre', '').strip()
        empresa   = request.form.get('empresa', '').strip()
        email     = request.form.get('email', '').strip()
        telefono  = request.form.get('telefono', '').strip()
        servicio  = request.form.get('servicio', '').strip()
        fecha     = request.form.get('fecha', '').strip()
        hora      = request.form.get('hora', '').strip()
        mensaje   = request.form.get('mensaje', '').strip()

        # Basic validation
        if not all([nombre, email, servicio, fecha, hora]):
            flash('Por favor, rellena todos los campos obligatorios.', 'error')
            return redirect(url_for('cita'))

        mydb = get_db()
        if mydb:
            try:
                mycursor = mydb.cursor()
                sql = (
                    "INSERT INTO citas "
                    "(nombre, empresa, email, telefono, servicio, fecha, hora, mensaje, created_at) "
                    "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
                )
                values = (nombre, empresa, email, telefono, servicio, fecha, hora, mensaje, datetime.now())
                mycursor.execute(sql, values)
                mydb.commit()
                flash('¡Cita solicitada con éxito! Nos pondremos en contacto contigo pronto.', 'success')
            except Error as e:
                print(f"[DB ERROR] {e}")
                flash('Ha ocurrido un error. Por favor, inténtalo de nuevo.', 'error')
            finally:
                mydb.close()
        else:
            flash('No se pudo conectar con la base de datos. Inténtalo más tarde.', 'error')

        return redirect(url_for('cita'))

    return render_template('cita.html')


@app.route('/contacto', methods=['GET', 'POST'])
def contacto():
    """Contact form for leads / inquiries."""
    if request.method == 'POST':
        nombre   = request.form.get('nombre', '').strip()
        empresa  = request.form.get('empresa', '').strip()
        email    = request.form.get('email', '').strip()
        telefono = request.form.get('telefono', '').strip()
        asunto   = request.form.get('asunto', '').strip()
        mensaje  = request.form.get('mensaje', '').strip()

        if not all([nombre, email, mensaje]):
            flash('Por favor, rellena todos los campos obligatorios.', 'error')
            return redirect(url_for('contacto'))

        mydb = get_db()
        if mydb:
            try:
                mycursor = mydb.cursor()
                sql = (
                    "INSERT INTO contactos "
                    "(nombre, empresa, email, telefono, asunto, mensaje, created_at) "
                    "VALUES (%s, %s, %s, %s, %s, %s, %s)"
                )
                values = (nombre, empresa, email, telefono, asunto, mensaje, datetime.now())
                mycursor.execute(sql, values)
                mydb.commit()
                flash('¡Mensaje enviado! Te contactaremos lo antes posible.', 'success')
            except Error as e:
                print(f"[DB ERROR] {e}")
                flash('Ha ocurrido un error. Por favor, inténtalo de nuevo.', 'error')
            finally:
                mydb.close()
        else:
            flash('No se pudo conectar con la base de datos. Inténtalo más tarde.', 'error')

        return redirect(url_for('contacto'))

    return render_template('contacto.html')


@app.route('/resenas', methods=['GET', 'POST'])
def resenas():
    """Review / testimonial submission form + listing."""
    if request.method == 'POST':
        nombre      = request.form.get('nombre', '').strip()
        empresa     = request.form.get('empresa', '').strip()
        cargo       = request.form.get('cargo', '').strip()
        valoracion  = request.form.get('valoracion', '5')
        comentario  = request.form.get('comentario', '').strip()

        if not all([nombre, comentario]):
            flash('Por favor, rellena al menos tu nombre y comentario.', 'error')
            return redirect(url_for('resenas'))

        try:
            valoracion = int(valoracion)
            if not 1 <= valoracion <= 5:
                raise ValueError
        except ValueError:
            valoracion = 5

        mydb = get_db()
        if mydb:
            try:
                mycursor = mydb.cursor()
                sql = (
                    "INSERT INTO resenas "
                    "(nombre, empresa, cargo, valoracion, comentario, aprobada, created_at) "
                    "VALUES (%s, %s, %s, %s, %s, %s, %s)"
                )
                values = (nombre, empresa, cargo, valoracion, comentario, 0, datetime.now())
                mycursor.execute(sql, values)
                mydb.commit()
                flash('¡Gracias por tu reseña! La revisaremos antes de publicarla.', 'success')
            except Error as e:
                print(f"[DB ERROR] {e}")
                flash('Ha ocurrido un error. Por favor, inténtalo de nuevo.', 'error')
            finally:
                mydb.close()
        else:
            flash('No se pudo conectar con la base de datos. Inténtalo más tarde.', 'error')

        return redirect(url_for('resenas'))

    # GET – show approved reviews
    reviews = []
    mydb = get_db()
    if mydb:
        try:
            mycursor = mydb.cursor(dictionary=True)
            mycursor.execute(
                "SELECT nombre, empresa, cargo, valoracion, comentario, created_at "
                "FROM resenas WHERE aprobada = 1 ORDER BY id DESC"
            )
            reviews = mycursor.fetchall()
        except Error as e:
            print(f"[DB ERROR] {e}")
        finally:
            mydb.close()

    return render_template('resenas.html', reviews=reviews)


# ── Run ──────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    app.run(debug=True)
