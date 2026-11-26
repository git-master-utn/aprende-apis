<img src="../img/02.svg" width="90" align="right" alt="">

# 02 · HTTP: petición y respuesta

**Objetivo:** entender el idioma de las APIs y hacer tus primeras peticiones con curl.

## Paso 0 · Prepara tu repositorio de práctica

Todos los ejercicios del curso se guardan aquí y el robot lo revisa. Hazlo **una sola vez**.

**1. 🌐 Crea el repo en GitHub** (con **tu** cuenta iniciada):

1. Clic en el **+** de arriba a la derecha → **New repository**.
2. **Repository name:** escribe **exactamente** `mi-practica-apis`.
3. Deja marcado **Public**.
4. Marca la casilla **Add a README file**.
5. Clic en el botón verde **Create repository**.

**2. 💻 Descárgalo a tu computadora.** Abre **Git Bash** (menú Inicio → escribe
*Git Bash* → Enter) y escribe estos comandos uno por uno, presionando **Enter**
después de cada uno. Cambia `TU-USUARIO` por tu usuario de GitHub:

```bash
cd ~/Downloads
git clone https://github.com/TU-USUARIO/mi-practica-apis.git
cd mi-practica-apis
mkdir respuestas datos diseno codigo
ls
```

✔️ **Resultado esperado:** `ls` muestra `codigo/  datos/  diseno/  README.md  respuestas/`,
y la línea donde escribes termina en `~/Downloads/mi-practica-apis (main)`.

> [!IMPORTANT]
> **Todos** los comandos del curso se escriben **dentro** de esta carpeta. Si
> cierras Git Bash, al abrirlo otra vez escribe primero:
>
> ```bash
> cd ~/Downloads/mi-practica-apis
> ```

> [!NOTE]
> Git no sube carpetas vacías: tus carpetas van a aparecer en GitHub cuando ya
> tengan archivos adentro.

## ¿Qué es HTTP?

**HTTP** es el idioma que usan el navegador, las apps y las APIs para platicar
por internet. Siempre funciona igual: el cliente manda una **petición** y el
servidor contesta con una **respuesta**.

```mermaid
sequenceDiagram
    participant C as 💻 Cliente
    participant S as 🌐 Servidor
    C->>S: GET /posts/1
    S-->>C: 200 OK + datos en JSON
```

## Las partes de una URL

```
https://jsonplaceholder.typicode.com/posts?userId=1
└─┬─┘   └────────────┬────────────┘└─┬──┘└───┬───┘
protocolo         dominio          ruta   parámetros
```

| Parte | Ejemplo | Qué es |
|---|---|---|
| **Protocolo** | `https` | Cómo se comunican. La **s** significa que va cifrado |
| **Dominio** | `jsonplaceholder.typicode.com` | El servidor al que le hablas |
| **Ruta** | `/posts` | Qué recurso quieres |
| **Parámetros** | `?userId=1` | Filtros u opciones extra (módulo 05) |

## La petición y la respuesta

| Petición | | Respuesta | |
|---|---|---|---|
| **Método** | `GET`, `POST`... | **Código de estado** | `200`, `404`... |
| **URL** | A dónde va | **Headers** | Datos sobre la respuesta |
| **Headers** | Datos sobre la petición | **Body** | Lo que te regresa |
| **Body** | Datos que envías (a veces) | | |

## Códigos de estado

| Grupo | Significa | Los más comunes |
|:-:|---|---|
| **2xx** ✅ | Salió bien | `200` OK · `201` Created · `204` No Content |
| **3xx** ↪️ | Te mandan a otro lado | `301` Moved Permanently · `304` Not Modified |
| **4xx** ⚠️ | Error tuyo | `400` Bad Request · `401` Unauthorized · `403` Forbidden · `404` Not Found |
| **5xx** 🔥 | Error del servidor | `500` Internal Server Error · `503` Service Unavailable |

> [!TIP]
> Regla fácil: **2xx** = bien, **4xx** = tú te equivocaste, **5xx** = el servidor se equivocó.

## curl: hablarle a una API desde la terminal

**curl** es un programa que hace peticiones HTTP desde la terminal. Ya viene
con Git Bash. Comprueba que lo tienes:

```bash
curl --version
```

**Tu primera petición:**

```bash
curl https://jsonplaceholder.typicode.com/posts/1
```

Te regresa una publicación en JSON.

**Ver también el código de estado y los headers** con `-i`:

```bash
curl -i https://jsonplaceholder.typicode.com/posts/1
```

Arriba aparece `HTTP/2 200` y varios headers, como `content-type: application/json`.
Después, una línea vacía y el body.

**Guardar la respuesta en un archivo** con `-o` (y `-s` para que no muestre la barra de progreso):

```bash
curl -s https://jsonplaceholder.typicode.com/posts/1 -o respuestas/get-post.json
cat respuestas/get-post.json
```

| Opción | Qué hace |
|---|---|
| `-i` | Muestra el código de estado y los headers |
| `-s` | Modo silencioso: sin barra de progreso |
| `-o archivo` | Guarda la respuesta en un archivo |
| `-v` | Muestra todo lo que pasa, paso a paso (para depurar) |

## ✏️ Ejercicio

💻 En Git Bash, dentro de `~/Downloads/mi-practica-apis`:

**1. Guarda la publicación 1:**

```bash
curl -s https://jsonplaceholder.typicode.com/posts/1 -o respuestas/get-post.json
cat respuestas/get-post.json
```

✔️ Debe mostrar una publicación con `"userId": 1`, `"id": 1`, `"title"` y `"body"`.

**2. Provoca un `404` y guarda la respuesta con sus headers:**

```bash
curl -s -i https://jsonplaceholder.typicode.com/posts/999999 -o respuestas/404.txt
cat respuestas/404.txt
```

✔️ La primera línea debe decir `HTTP/2 404` (o `HTTP/1.1 404 Not Found`).

**3. Sube tus archivos:**

```bash
git add .
git commit -m "Módulo 02: mis primeras peticiones HTTP"
git push
```

La primera vez se abre una ventana para iniciar sesión: elige **Sign in with
your browser**, entra con **tu** cuenta y da clic en **Authorize**.

✔️ **Resultado esperado:** Git Bash termina con una línea parecida a `main -> main`,
y 🌐 en `github.com/TU-USUARIO/mi-practica-apis` aparece la carpeta `respuestas`
con tus dos archivos.

## 🔎 Evidencia para el reto final

> [!IMPORTANT]
> En tu `mi-practica-apis` deben estar `respuestas/get-post.json` (la publicación
> en JSON) y `respuestas/404.txt` (con el código `404`).

> [!TIP]
> **¿Ya quedó bien?** Haz `git push` y comenta `/revisar` en tu Issue de avance.
> Si todavía no lo tienes, ábrelo aquí: [📈 Revisar mi avance](https://github.com/git-master-utn/aprende-apis/issues/new?template=revisar-avance.md&title=Revisar+mi+avance).

## ✅ Antes de continuar

- [ ] Mi repo `mi-practica-apis` es público y tiene las carpetas del curso
- [ ] Conozco las partes de una URL, una petición y una respuesta
- [ ] Sé qué significan los códigos 2xx, 4xx y 5xx
- [ ] Sé usar curl con `-i`, `-s` y `-o`

---

[⬅️ Anterior: 01 · ¿Qué es una API?](../01-que-es-una-api/) · [🏠 Inicio](../README.md) · [Siguiente: 03 · JSON ➡️](../03-json/)
