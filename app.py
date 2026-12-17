
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="pl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Wesołych Świąt!</title>
    <style>
        body {
            background: linear-gradient(135deg, #123c2b, #176b45);
            color: white;
            font-family: Arial, sans-serif;
            text-align: center;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            margin: 0;
        }
        .card {
            background: rgba(255,255,255,0.12);
            padding: 45px 30px;
            border-radius: 25px;
            max-width: 500px;
            margin: 20px;
            box-shadow: 0 10px 35px #0005;
        }
        h1 {
            color: #ffdf80;
            font-size: 38px;
        }
        .tree {
            font-size: 90px;
        }
        p {
            font-size: 19px;
            line-height: 1.6;
        }
        button {
            background: #d62828;
            color: white;
            border: none;
            padding: 15px 25px;
            border-radius: 12px;
            font-size: 17px;
            cursor: pointer;
        }
        button:hover {
            background: #a71919;
        }
        #message {
            margin-top: 20px;
            color: #ffdf80;
            font-size: 20px;
        }
    </style>
</head>
<body>
    <div class="card">
        <div class="tree">🎄</div>
        <h1>Wesołych Świąt!</h1>
        <p>
            Życzymy Ci magicznych Świąt Bożego Narodzenia,
            dużo zdrowia, szczęścia, radości
            oraz spełnienia wszystkich marzeń!
        </p>
        <button onclick="showWish()">
            Kliknij po życzenia 🎁
        </button>
        <div id="message"></div>
    </div>

    <script>
        function showWish() {
            document.getElementById("message").innerHTML =
                "🎅 Ho, ho, ho! Wesołych Świąt! ❤️";
        }
    </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

