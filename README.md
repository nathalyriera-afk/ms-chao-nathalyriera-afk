# ms-chao

Proyecto mínimo en Python que imprime `chao mundo` en la consola. El Dockerfile
original se conserva; `Dockerfile.python` contiene la configuración de Python.

Para construir y ejecutar la imagen Python:

```sh
docker build -f Dockerfile.python -t ms-chao .
docker run --rm ms-chao
```
ms-chao-nathalyriera-afk