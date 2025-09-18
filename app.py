from flask import Flask, render_template, request, redirect, url_for, make_response

app = Flask(__name__)

#Dicionário de contas, temporário para o 3o bimestre
contas = {1: {"usuario": "admin", "email": "admin@gmail.com", "senha": "abc"}}
id_atual = 1

@app.route("/")
def pagina_inicial():
    usuario = request.cookies.get("usuario")
    return render_template("pagina_inicial.html", usuario=usuario)

@app.route("/login", methods=["GET", "POST"])
def login():
    mensagem = ""
    if request.method == "POST":
        #email_usuario representa o campo do formulário que pode conter ou o email ou o nome de usuário
        email_usuario = request.form['email_usuario']
        senha = request.form['senha']
        id = verificar_login(email_usuario, senha)
        if not id:
            mensagem = "Não foi possivel fazer o login. Senha incorreta."
        else:
            resposta = make_response(redirect(url_for("pagina_inicial")))
            resposta.set_cookie("usuario", contas[id]["usuario"])
            return resposta
    return render_template("login.html", mensagem = mensagem)

def verificar_login(email_usuario, senha):
    for id in contas:
        #O login pode ser feito com o nome de usuário ou o email da conta
        if (email_usuario == contas[id]["usuario"] or email_usuario == contas[id]["email"]) and senha == contas[id]["senha"]:
            return id
    else:
        return False

@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    global id_atual
    mensagem = ""
    if request.method == "POST":
        usuario = request.form['usuario']
        email = request.form['email']
        senha = request.form['senha']
        for id in contas:
            if usuario == contas[id]["usuario"] or email == contas[id]["email"]:
                mensagem = "Usuário e(ou) email já utilizado(s)"
        else:
            id_atual += 1
            contas[id_atual]={"usuario": usuario, "email": email, "senha": senha}
            return redirect(url_for("login"))

    return render_template("cadastro.html", mensagem=mensagem)

@app.route("/logout")
def logout():
    resposta = make_response(redirect(url_for('pagina_inicial')))
    resposta.set_cookie('usuario', '', expires=0)
    return resposta

if __name__ == '__main__':
    app.run(debug=True)