<img src="../img/05.svg" width="90" align="right" alt="">

# 05 · Parámetros y headers

**Objetivo:** pedir exactamente lo que necesitas y mandar información extra en la petición.

## Dos tipos de parámetros

| Tipo | Dónde va | Ejemplo | Para qué |
|---|---|---|---|
| **De ruta** (*path*) | Dentro de la ruta | `/posts/1` | Decir **cuál** recurso |
| **De consulta** (*query*) | Después de `?` | `/posts?userId=1` | **Filtrar**, ordenar o paginar |

Varios parámetros de consulta se unen con `&`:

```
/comments?postId=1&email=Eliseo@gardner.biz
```

> [!IMPORTANT]
> En la terminal, **pon la URL entre comillas** cuando lleve `?` o `&`. Sin
> comillas, Git Bash interpreta el `&` como otra cosa y el comando falla.

```bash
curl -s "https://jsonplaceholder.typicode.com/posts?userId=1"
```

## Headers

Los **headers** son datos extra que viajan con la petición o la respuesta, como
el remitente y el tipo de paquete en un envío.

| Header | Va en | Para qué |
|---|---|---|
| `Content-Type: application/json` | Petición o respuesta | El body va en JSON |
| `Accept: application/json` | Petición | Pido que me respondan en JSON |
| `Authorization: Bearer TOKEN` | Petición | Me identifico (módulo 06) |
| `User-Agent: curl/8.x` | Petición | Qué programa hace la petición |
| `Cache-Control` | Respuesta | Cuánto tiempo guardar la respuesta |

En curl, cada header se manda con `-H "Nombre: valor"`.

## Postman Echo: un espejo para practicar

**Postman Echo** es una API que te **regresa lo que le mandas**, así ves qué
salió realmente de tu computadora:

```bash
curl -s "https://postman-echo.com/get?curso=apis&modulo=5"
```

Responde con `"args": { "curso": "apis", "modulo": "5" }`: los parámetros que mandaste.

```bash
curl -s https://postman-echo.com/headers -H "Accept: application/json"
```

Responde con todos los headers que recibió.

```mermaid
sequenceDiagram
    participant C as 💻 curl
    participant E as 🪞 Postman Echo
    C->>E: GET /headers + X-Alumno: ana
    E-->>C: "headers": { "x-alumno": "ana", ... }
```

## ✏️ Ejercicio

💻 En Git Bash, dentro de `~/Downloads/mi-practica-apis`.

**1. Filtra** las publicaciones del usuario 1 y guárdalas. Fíjate en las **comillas**
alrededor de la dirección:

```bash
curl -s "https://jsonplaceholder.typicode.com/posts?userId=1" -o respuestas/filtro.json
cat respuestas/filtro.json
```

✔️ Debe mostrar una lista `[ ... ]` donde **todas** las publicaciones dicen `"userId": 1`.

**2. Manda un header propio** con tu usuario de GitHub. Cambia `TU-USUARIO` por el
tuyo, **exactamente** como aparece en tu perfil:

```bash
curl -s https://postman-echo.com/headers -H "X-Alumno: TU-USUARIO" -o respuestas/headers.json
cat respuestas/headers.json
```

✔️ Dentro de la respuesta debe aparecer `"x-alumno": "tu-usuario"`. Postman Echo
escribe el nombre del header en minúsculas; es normal.

**3. Prueba sin guardar** varios parámetros a la vez:

```bash
curl -s "https://postman-echo.com/get?nombre=TuNombre&grupo=IRIC911"
```

✔️ En `"args"` aparecen `nombre` y `grupo` con los valores que mandaste.

**4. Sube tus archivos:**

```bash
git add .
git commit -m "Módulo 05: parámetros y headers"
git push
```

✔️ **Resultado esperado:** 🌐 en tu repo, la carpeta `respuestas` tiene `filtro.json`
y `headers.json`.

## 🔎 Evidencia para el reto final

> [!IMPORTANT]
> `respuestas/filtro.json` debe tener solo publicaciones del usuario 1, y
> `respuestas/headers.json` debe mostrar tu header `x-alumno` **con tu usuario de GitHub**.

> [!TIP]
> **¿Ya quedó bien?** Haz `git push` y comenta `/revisar` en tu Issue de avance.
> Si todavía no lo tienes, ábrelo aquí: [📈 Revisar mi avance](https://github.com/git-master-utn/aprende-apis/issues/new?template=revisar-avance.md&title=Revisar+mi+avance).

## ✅ Antes de continuar

- [ ] Sé la diferencia entre parámetros de ruta y de consulta
- [ ] Sé mandar headers con `-H`
- [ ] Pongo la URL entre comillas cuando lleva `?` o `&`

---

[⬅️ Anterior: 04 · REST y CRUD](../04-rest-y-crud/) · [🏠 Inicio](../README.md) · [Siguiente: 06 · Autenticación ➡️](../06-autenticacion/)
