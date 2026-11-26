<img src="../img/04.svg" width="90" align="right" alt="">

# 04 · REST y CRUD

**Objetivo:** entender cómo se organiza una API REST y crear, editar y borrar datos.

## Recursos y endpoints

En una API REST todo es un **recurso**: publicaciones, usuarios, productos...
Cada recurso tiene una dirección, y a cada combinación de **método + dirección**
se le llama **endpoint**.

| Endpoint | Qué hace |
|---|---|
| `GET /posts` | Lista todas las publicaciones |
| `GET /posts/1` | Trae la publicación 1 |
| `POST /posts` | Crea una publicación nueva |
| `PUT /posts/1` | Reemplaza completa la publicación 1 |
| `PATCH /posts/1` | Cambia solo una parte de la publicación 1 |
| `DELETE /posts/1` | Borra la publicación 1 |

Fíjate: la dirección **no dice la acción** (no existe `/crear-post`). La acción
la dice el **método**.

## CRUD

Las cuatro operaciones básicas con datos se llaman **CRUD**:

```mermaid
flowchart LR
    C["C · Create<br/>POST"] --- R["R · Read<br/>GET"]
    R --- U["U · Update<br/>PUT / PATCH"]
    U --- D["D · Delete<br/>DELETE"]
```

| Letra | Operación | Método | Código típico |
|:-:|---|:-:|:-:|
| **C** | Crear | `POST` | `201` Created |
| **R** | Leer | `GET` | `200` OK |
| **U** | Actualizar | `PUT` / `PATCH` | `200` OK |
| **D** | Borrar | `DELETE` | `200` OK o `204` No Content |

## PUT contra PATCH

- **PUT** reemplaza **todo** el recurso: mandas el objeto completo.
- **PATCH** cambia **solo** lo que mandas.

## Mandar datos con curl

Para crear o editar, la petición lleva un **body en JSON**. En curl:

| Opción | Qué hace |
|---|---|
| `-X POST` | Elige el método |
| `-H "Content-Type: application/json"` | Avisa que el body va en JSON |
| `-d @archivo.json` | Manda el contenido de un archivo como body |

> [!TIP]
> Guardar el body en un archivo y mandarlo con `-d @archivo.json` evita los
> problemas con las comillas en la terminal.

## ✏️ Ejercicio

💻 En Git Bash, dentro de `~/Downloads/mi-practica-apis`.

**1. Crea el archivo con el body** `datos/nueva-publicacion.json`:

```bash
cd datos
notepad nueva-publicacion.json
```

Windows pregunta *"¿Desea crear un archivo nuevo?"*: da clic en **Sí**.

📝 Pega esto en el Bloc de notas, guarda con **Ctrl + S** y ciérralo:

```json
{
  "title": "Mi primera publicación",
  "body": "Aprendiendo APIs en la UTN",
  "userId": 1
}
```

💻 Regresa a la carpeta principal:

```bash
cd ..
```

**2. Crea (POST)** y guarda la respuesta. Es un solo comando largo; escríbelo en una línea:

```bash
curl -s -X POST https://jsonplaceholder.typicode.com/posts -H "Content-Type: application/json; charset=UTF-8" -d @datos/nueva-publicacion.json -o respuestas/post.json
cat respuestas/post.json
```

✔️ Debe mostrar tu publicación y al final `"id": 101`: el servidor le asignó un id nuevo.
Si sale `Warning: Couldn't read data from file`, el archivo del paso 1 no se llama
exactamente `datos/nueva-publicacion.json`.

**3. Reemplaza (PUT)**, solo para practicar (no se guarda):

```bash
curl -s -X PUT https://jsonplaceholder.typicode.com/posts/1 -H "Content-Type: application/json; charset=UTF-8" -d '{"id": 1, "title": "Título nuevo", "body": "Texto nuevo", "userId": 1}'
```

✔️ Regresa la publicación 1 con el título nuevo.

**4. Cambia una parte (PATCH):**

```bash
curl -s -X PATCH https://jsonplaceholder.typicode.com/posts/1 -H "Content-Type: application/json; charset=UTF-8" -d '{"title": "Solo cambio el título"}'
```

✔️ Regresa la publicación 1 completa, solo con el título cambiado.

**5. Borra (DELETE)** y mira el código:

```bash
curl -s -i -X DELETE https://jsonplaceholder.typicode.com/posts/1
```

✔️ La primera línea dice `HTTP/2 200` y el body es `{}`.

**6. Sube tus archivos:**

```bash
git add .
git commit -m "Módulo 04: CRUD con curl"
git push
```

✔️ **Resultado esperado:** 🌐 en tu repo aparecen `datos/nueva-publicacion.json` y
`respuestas/post.json`.

> [!NOTE]
> Fíjate en las comillas: el body del PUT y del PATCH va entre comillas **simples**
> `'...'` por fuera y comillas **dobles** `"..."` por dentro.

## 🔎 Evidencia para el reto final

> [!IMPORTANT]
> `respuestas/post.json` debe ser la respuesta de tu POST: con `"id": 101` y tu `title`.

> [!TIP]
> **¿Ya quedó bien?** Haz `git push` y comenta `/revisar` en tu Issue de avance.
> Si todavía no lo tienes, ábrelo aquí: [📈 Revisar mi avance](https://github.com/git-master-utn/aprende-apis/issues/new?template=revisar-avance.md&title=Revisar+mi+avance).

## ✅ Antes de continuar

- [ ] Sé qué es un recurso y un endpoint
- [ ] Sé qué método corresponde a cada letra de CRUD
- [ ] Sé la diferencia entre PUT y PATCH
- [ ] Hice un POST con curl y guardé la respuesta

---

[⬅️ Anterior: 03 · JSON](../03-json/) · [🏠 Inicio](../README.md) · [Siguiente: 05 · Parámetros y headers ➡️](../05-parametros-y-headers/)
