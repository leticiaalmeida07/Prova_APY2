from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == "__main__":
    app.run(debug=True)


@app.route(" /soma/valor1=<int:v1>/valor2=<int:v2>")
def soma(v5,v6):
  return f' soma  {v5} e {v6} é igual a {v5+v6} '

@app.route("/subtrair/valor1=<int:v1>/valor2=<int:v2>")
def subtrair(v5, v6):
    return f'soma os valores {v5} e {v6} é igual a {v5 - v6}'

@app.route("/multiplicar/valor1=<int:v1>/valor2=<int:v2>")
def multiplicar(v5, v6):                
    return f'soma os valores {v5} e {v6} é igual a {v5 * v6}'

@app.route("/dividir/valor1=<int:v1>/valor2=<int:v2>")
def dividir(v5, v6): 
   if v6 == 0:
         return "erro: Divisão por zero não é permitida."
   else:
       return f'soma os valores {v5} e {v6} = {v5 / v6}'
   
if __name__ == "__main__":
    app.run(debug=True)

print("servidor rodando")
       
