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

## 🧯 Problemas comunes en Git Bash

| Ves esto | Qué pasó | Solución |
|---|---|---|
| `command not found` con símbolos raros, como `$'\302\226cd'` | Copiaste el comando de WhatsApp, un PDF o una página y se pegó un carácter invisible | Borra la línea y **escribe el comando a mano** |
| `No such file or directory` al hacer `cd` | La ruta está mal escrita o usaste `\` | En Git Bash las rutas van con `/`: `cd ~/Downloads/mi-carpeta`. Usa `ls` para ver qué carpetas hay |
| `fatal: not a git repository` | No estás dentro de la carpeta del repo | Entra con `cd`. Arriba de donde escribes debe decir `(main)` |
| Pegar con **Ctrl + V** no hace nada | Git Bash usa otro atajo | Clic derecho → **Paste**, o **Shift + Insert** |
| Una pantalla llena de `~` donde no puedes escribir | Git abrió el editor **Vim** | Escribe `:wq` y presiona **Enter** |
| `Permission denied` o error `403` con el nombre de **otra** cuenta | La compu tiene guardada la cuenta de otra persona | `git credential-manager github logout USUARIO-QUE-APARECE` y repite el `git push` |
| `! [rejected] ... (fetch first)` | GitHub tiene cambios que tu compu no | `git pull --no-edit` y luego `git push` |
| `nothing to commit, working tree clean` | No hay cambios nuevos, o no guardaste el archivo | Guarda con **Ctrl + S** en el Bloc de notas y revisa con `git status` |
| `remote origin already exists` | Ya habías conectado el repo con GitHub | No pasa nada: sigue con el siguiente comando |
| El Bloc de notas guardó `archivo.json.txt` | Windows agregó `.txt` al nombre | Crea los archivos con `notepad nombre.json` desde Git Bash, como dice el curso |

---

[🏠 Inicio](README.md)
