from flask import Flask, render_template_string

app = Flask(__name__)

# HTML completo con estilos incluidos
pagina = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Bienvenida</title>
    <style>
        body {
            margin: 0;
            padding: 0;
            font-family: Arial, Helvetica, sans-serif;
            background: linear-gradient(135deg, #4a90e2, #7ec8e3);
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            color: white;
        }

        .card {
            background: rgba(255, 255, 255, 0.15);
            padding: 40px 60px;
            border-radius: 20px;
            text-align: center;
            backdrop-filter: blur(10px);
            box-shadow: 0 8px 20px rgba(0,0,0,0.2);
        }

        h1 {
            font-size: 2.5rem;
            margin-bottom: 10px;
        }

        p {
            font-size: 1.2rem;
            opacity: 0.9;
        }
    </style>
</head>

<body>
    <div class="card">
        <h1>Hola Nayhely Valle ✨</h1>
        <p>Bienvenida a tu aplicación Flask desplegada con CI/CD y Docker.</p>
    </div>
</body>
</html>
"""

@app.route("/")
def inicio():
    return render_template_string(pagina)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
