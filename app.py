from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    juegos = [
        {'titulo': 'The Legend of Zelda: Breath of the Wild', 'genero': 'Aventura', 'plataforma': 'Nintendo Switch'},
        {'titulo': 'God of War (2018)', 'genero': 'Acción', 'plataforma': 'PlayStation 4'},
        {'titulo': 'Hades', 'genero': 'Roguelike', 'plataforma': 'PC, Nintendo Switch'},
        {'titulo': 'Elden Ring', 'genero': 'RPG', 'plataforma': 'PC, PlayStation 5, Xbox Series X'}
    ]
    return render_template('index.html', lista_juegos=juegos)

if __name__ == '__main__':
    app.run(debug=True)