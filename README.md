# ms-chao-nathalyriera-afk

Aplicativo mínimo en TypeScript que imprime `HOLA MUNDO 2` en la consola.
El Dockerfile utiliza dos etapas: compila TypeScript a JavaScript y luego
ejecuta solo el resultado compilado en una imagen Node.js Alpine.

Para construir y ejecutar la imagen Docker:

```sh
docker build -t hola-mundo-node .
docker run --rm hola-mundo-node
```
ms-chao-nathalyriera-afk