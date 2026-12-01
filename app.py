from flask import Flask

app = Flask(__name__)

PAGE = """<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Hola Mundo - DevOps</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      display: grid;
      place-items: center;
      font-family: system-ui, -apple-system, Segoe UI, sans-serif;
      background: radial-gradient(circle at top, #1b1640, #05071a 65%);
      color: #f5f5fa;
    }
    main {
      width: min(92vw, 560px);
      padding: 40px 32px;
      text-align: center;
      border: 1px solid #2a2550;
      border-radius: 24px;
      background: linear-gradient(160deg, #100d29, #1b1640);
    }
    h1 { margin: 0 0 12px; color: #20c9df; font-size: clamp(2rem, 7vw, 3rem); }
    p { margin: 8px 0; color: #aaa8c8; }
    strong { color: #f5f5fa; }
  </style>
</head>
<body>
  <main>
    <h1>Hola Mundo</h1>
    <p><strong>Aplicación web de práctica DevOps</strong></p>
    <p>Python + Flask + Docker</p>
  </main>
</body>
</html>
"""


@app.get("/")
def hello():
    return PAGE


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
