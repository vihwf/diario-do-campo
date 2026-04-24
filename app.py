from flask import Flask, render_template, url_for, flash, request, redirect 
import sqlite3

app = Flask(__name__)
app.secret_key = 'agro2026'

def init_db():
    conexao = sqlite3.connect('agro.db')
    cursor = conexao.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS usuarios (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT, email TEXT, senha TEXT) ")
    conexao.commit()
    conexao.close()
    
init_db()

@app.route('/login', methods = ['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        senha = request.form.get('senha')

        conexao = sqlite3.connect('agro.db')
        cursor = conexao.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE email = ? AND senha = ?", (email, senha))
        usuario = cursor.fetchone()
        conexao.close()

        if usuario:
            return redirect(url_for('index'))
        else:
            flash('E-mail ou senha incorretos! Tente novamente.')
            return redirect(url_for('login'))
    
    return render_template('login.html')

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        senha = request.form.get('senha')

        conexao = sqlite3.connect('agro.db')
        cursor = conexao.cursor()
        cursor.execute("INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)", (nome, email, senha))
        conexao.commit()
        conexao.close()
        return redirect(url_for('login'))
    
    return render_template('cadastro.html')

@app.route('/index')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)