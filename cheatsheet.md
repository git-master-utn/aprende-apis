# 📋 Cheatsheet de APIs

Todo lo del curso en una sola página.

## Partes de una URL

```
https://jsonplaceholder.typicode.com/posts?userId=1
protocolo · dominio · ruta · parámetros
```

## Métodos HTTP y CRUD

| Método | CRUD | Para qué | Lleva body | Responde |
|:-:|:-:|---|:-:|:-:|
| `GET` | Read | Leer | No | `200` |
| `POST` | Create | Crear | Sí | `201` |
| `PUT` | Update | Reemplazar completo | Sí | `200` |
| `PATCH` | Update | Cambiar una parte | Sí | `200` |
| `DELETE` | Delete | Borrar | No | `200` o `204` |

## Códigos de estado

| Código | Significa |
|:-:|---|
| `200` OK | Todo bien |
| `201` Created | Se creó algo |
| `204` No Content | Bien, sin nada que regresar |
| `301` Moved Permanently | Se cambió de dirección |
| `400` Bad Request | La petición está mal hecha |
| `401` Unauthorized | No sabe quién eres |
| `403` Forbidden | Sabe quién eres, pero no tienes permiso |
| `404` Not Found | No existe |
| `500` Internal Server Error | Falló el servidor |
| `503` Service Unavailable | El servidor no está disponible |

## curl

| Comando | Qué hace |
|---|---|
| `curl URL` | GET y muestra el body |
| `curl -i URL` | Muestra código de estado y headers |
| `curl -s URL` | Sin barra de progreso |
| `curl -v URL` | Todo el detalle, para depurar |
| `curl URL -o archivo` | Guarda la respuesta |
| `curl -X POST URL` | Elige el método |
| `curl -H "Nombre: valor" URL` | Manda un header |
| `curl -d @datos.json URL` | Manda un archivo como body |
| `curl -u usuario:contraseña URL` | Autenticación Basic |
| `curl "URL?a=1&b=2"` | URL con parámetros (¡entre comillas!) |

```bash
curl -s -X POST https://jsonplaceholder.typicode.com/posts \
  -H "Content-Type: application/json; charset=UTF-8" \
  -d @datos/nueva-publicacion.json
```

## JSON

| Tipo | Ejemplo |
|---|---|
| Texto | `"Ana"` (comillas dobles) |
| Número | `9` |
| Booleano | `true` / `false` |
| Nulo | `null` |
| Lista | `["a", "b"]` |
| Objeto | `{ "nombre": "Ana" }` |

Errores comunes: comillas simples, nombres sin comillas, coma al final, `True` con mayúscula.

## Headers comunes

| Header | Para qué |
|---|---|
| `Content-Type: application/json` | El body va en JSON |
| `Accept: application/json` | Pido JSON |
| `Authorization: Bearer TOKEN` | Token de acceso |
| `Authorization: Basic BASE64` | Usuario y contraseña |
| `X-API-Key: LLAVE` | API key |

## Seguridad

- Usa siempre **HTTPS**.
- Guarda tus llaves en `.env` y agrega `.env` a `.gitignore`.
- Si subes una llave por error: **revócala** y genera otra.

## Reglas de diseño REST

- Sustantivos en plural: `/alumnos`, no `/obtenerAlumnos`.
- La acción la dice el método.
- Anida relaciones: `/alumnos/7/calificaciones`.
- Versiona: `/v1/...`.
- Responde el código correcto y errores en JSON.

## Python y JavaScript

```python
import requests
r = requests.get("https://jsonplaceholder.typicode.com/posts", params={"userId": 1})
print(r.status_code, r.json())
```

```javascript
const r = await fetch("https://jsonplaceholder.typicode.com/posts?userId=1");
console.log(r.status, await r.json());
```

---

[🏠 Inicio](README.md)
