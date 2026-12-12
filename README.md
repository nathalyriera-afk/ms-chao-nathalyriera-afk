# ms-chao

Servicio HTTP mínimo en Python: responde a solicitudes GET con `chao mundo http`.
El Dockerfile original se conserva; `Dockerfile.python` contiene la configuración
de Python.

Para construir y ejecutar la imagen Python, y probar el endpoint raíz:

```sh
docker build -f Dockerfile.python -t ms-chao .
docker run --rm -p 8001:8001 ms-chao
curl http://localhost:8001/
```

GitHub Actions construye la imagen en cada push a `main`; no la publica en un
registro.
ms-chao-nathalyriera-afk