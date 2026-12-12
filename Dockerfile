##Etapa de compilacion
FROM node:27.0.0-alpha.0.0.0-alpine3.23 AS build

WORKDIR /app
COPY package.json package-lock.json ./
RUN npm install --no-audit --no-fund

COPY tsconfig.json ./
COPY src ./src
RUN npm run build

## Etapa de construcion
FROM node:27.0.0-alpha.0.0.0-alpine3.23 AS runtime

WORKDIR /app
COPY --from=build /app/dist ./dist

## Etapa de runtime
CMD ["node", "dist/main.js"]
