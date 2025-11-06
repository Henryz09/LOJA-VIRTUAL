from flask import Flask, render_template, request, redirect, url_for

import mysql.connector

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="senai",
        database="bdprodutos"
    )

@app.route('/')
def index():
    return render_template("produtos/cadastrar.html")

@app.route('/produtos/cadastrar', methods=["GET", "POST"])
def cadastrarProduto():
    if request.method == "POST":
        nome = request.form["nome"]
        descricao = request.form["descricao"]
        preco = request.form["preco"]
        fabricante = request.form["fabricante"]

        try:
            preco = float(preco)  

            conn = get_connection()
            cursor = conn.cursor()

            sql = """
                INSERT INTO tbprodutos (nome, descricao, preco, fabricante)
                VALUES (%s, %s, %s, %s)
            """
            valores = (nome, descricao, preco, fabricante)

            cursor.execute(sql, valores)
            conn.commit()

            mensagem = "Produto cadastrado com sucesso!"

            cursor.close()
            conn.close()
            return f"""
                <script>
                    alert("{mensagem}");
                    window.location.href = "/produtos/cadastrar";
                </script>
            """

        except Exception as e:
            erro = str(e).replace('"', '\\"')
            return f"""
                <script>
                    alert("Erro ao cadastrar produto: {erro}");
                    window.history.back();
                </script>
            """
    else:
        return render_template("produtos/cadastrar.html")


if __name__ == '__main__':
    app.run(debug=False)