# Práctica Final DevOps CI/CD con GitHub

Aplicación web "Hola Mundo" en Flask con prueba unitaria, Docker y pipeline CI/CD en GitHub Actions.

## Entregables
- **Repositorio público:** https://github.com/LeydiD23/hola-mundo-devops
- **URL en producción (GitHub Pages):** https://leydid23.github.io/hola-mundo-devops/
- **Imagen Docker (Docker Hub):** https://hub.docker.com/r/leydi23/hola-mundo-devops
- **Render (opcional, servicio Flask):** crear Web Service desde `docker.io/leydi23/hola-mundo-devops:latest` y agregar `RENDER_DEPLOY_HOOK_URL` como secret para auto-deploy.

## Estructura
- `app.py`: aplicación Flask (`/` y `/health`)
- `test_app.py`: pruebas unitarias con pytest
- `Dockerfile`: imagen Docker (gunicorn, soporta `$PORT`)
- `.github/workflows/ci-cd.yml`: pipeline CI/CD
- `public/`: versión estática publicada en GitHub Pages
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
3. Construye y sube la imagen a Docker Hub (`leydi23/hola-mundo-devops:latest` + tag por commit)
4. Publica la aplicación en producción (GitHub Pages)
5. (Opcional) Dispara el despliegue en Render si existe `RENDER_DEPLOY_HOOK_URL`

### Secrets en GitHub (ya configurados)
- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`
- `RENDER_DEPLOY_HOOK_URL` (opcional, para desplegar el contenedor en Render)
