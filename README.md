# Práctica Final DevOps CI/CD con GitHub

Aplicación web "Hola Mundo" en Flask con prueba unitaria, Docker y pipeline CI/CD en GitHub Actions.

- **Repo:** https://github.com/LeydiD23/hola-mundo-devops
- **Producción (Render):** _(pegar URL aquí tras el despliegue)_

## Estructura
- `app.py`: aplicación Flask (`/` y `/health`)
- `test_app.py`: pruebas unitarias con pytest
- `Dockerfile`: imagen Docker (gunicorn, soporta `$PORT`)
- `.github/workflows/ci-cd.yml`: pipeline CI/CD
- `render.yaml`: definición del servicio en Render

## Ejecutar localmente
```bash
pip install -r requirements.txt
python app.py
```
Abrir: http://localhost:5000

## Ejecutar pruebas
```bash
pytest -q
```

## Docker
```bash
docker build -t hola-mundo-devops .
docker run -p 5000:5000 hola-mundo-devops
```

## CI/CD (GitHub Actions)
El workflow se ejecuta en cada `push` a `main` y:
1. Instala dependencias
2. Ejecuta la prueba unitaria (`pytest`)
3. Construye y sube la imagen a Docker Hub (`leydi23/hola-mundo-devops`)
4. Dispara el despliegue en Render (Deploy Hook)

### Secrets requeridos en GitHub
Configurar en `Settings > Secrets and variables > Actions`:
- `DOCKERHUB_USERNAME`: usuario de Docker Hub
- `DOCKERHUB_TOKEN`: token de acceso de Docker Hub
- `RENDER_DEPLOY_HOOK_URL`: deploy hook del servicio en Render

## Despliegue en Render
1. Crear un **Web Service** en Render desde la imagen de Docker Hub: `docker.io/leydi23/hola-mundo-devops:latest` (o usar `render.yaml`).
2. Puerto/health: usa `$PORT` y `GET /health` (ya configurado).
3. Copiar el **Deploy Hook** y guardarlo como secret `RENDER_DEPLOY_HOOK_URL` en GitHub.
4. Hacer push a `main` para que el pipeline despliegue automáticamente.
