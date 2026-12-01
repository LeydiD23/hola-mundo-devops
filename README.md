# Hola Mundo DevOps

Aplicación web mínima en Python + Flask para practicar el ciclo DevOps con Docker.

Producción: <https://leydid23.github.io/hola-mundo-devops/>

## Ejecutar localmente

```bash
pip install -r requirements.txt
python app.py
```

Abrir `http://localhost:5000`.

## Construir y ejecutar con Docker

```bash
docker build -t hola-mundo-devops:1.1 .
docker run -d --name hola-mundo -p 8091:5000 hola-mundo-devops:1.1
```

Abrir `http://localhost:8091` y verificar salud en `http://localhost:8091/health`.

## Publicar en Docker Hub

```bash
docker tag hola-mundo-devops:1.1 leydi23/hola-mundo-devops:1.1
docker push leydi23/hola-mundo-devops:1.1
```

Imagen pública: <https://hub.docker.com/r/leydi23/hola-mundo-devops>

## Pipeline CI/CD

El workflow `.github/workflows/ci-cd.yml` se ejecuta al hacer push a `main` o de forma manual. Construye la imagen, la publica en Docker Hub con el tag `latest` y el SHA del commit, despliega la página estática en GitHub Pages y, opcionalmente, dispara el despliegue en Render.

Configurar en GitHub los siguientes secretos:

- `DOCKERHUB_USERNAME`: `leydi23` (obligatorio)
- `DOCKERHUB_TOKEN`: token de acceso de Docker Hub (obligatorio)
- `RENDER_API_KEY`: API key de Render (opcional)
- `RENDER_SERVICE_ID`: ID del servicio web en Render (opcional)

## Despliegue en GitHub Pages

La página de producción se publica desde `public/index.html` mediante GitHub Actions. URL: <https://leydid23.github.io/hola-mundo-devops/>

## Despliegue opcional en Render

El archivo `render.yaml` define un servicio web basado en la imagen pública de Docker Hub y usa `/health` como ruta de verificación. La aplicación escucha en el puerto indicado por la variable `PORT`; en local usa `5000` por defecto. Para activarlo, agrega los secretos `RENDER_API_KEY` y `RENDER_SERVICE_ID` y ejecuta el workflow.
