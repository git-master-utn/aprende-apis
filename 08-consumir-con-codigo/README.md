<img src="../img/08.svg" width="90" align="right" alt="">

# 08 · Consumir una API con código

**Objetivo:** hacer desde un programa lo mismo que hiciste con curl.

Hasta ahora tú escribías cada petición. En una app real, el **código** hace las
peticiones solo. Elige **una** de las dos opciones: Python o JavaScript.

```mermaid
flowchart LR
    P["🐍 Tu programa"] --> A["🌐 API"]
    A --> J["JSON"]
    J --> P2["Tu programa usa<br/>los datos"]
```

## Opción A · Python

Necesitas tener [Python](https://www.python.org/downloads/) instalado. En Windows,
al instalarlo marca **Add Python to PATH**.

1. Instala la librería `requests`:
   ```bash
   pip install requests
   ```
2. Crea `codigo/consumir_api.py` dentro de `mi-practica-apis`:

   ```python
   import requests

   URL = "https://jsonplaceholder.typicode.com"

   # GET: traer las publicaciones del usuario 1
   respuesta = requests.get(f"{URL}/posts", params={"userId": 1})
   print("Código:", respuesta.status_code)

   publicaciones = respuesta.json()
   print("Publicaciones del usuario 1:", len(publicaciones))
   for p in publicaciones[:3]:
       print("-", p["title"])

   # POST: crear una publicación
   nueva = {"title": "Desde Python", "body": "Mi primer POST con código", "userId": 1}
   creada = requests.post(f"{URL}/posts", json=nueva)
   print("Código:", creada.status_code, "| id asignado:", creada.json()["id"])
   ```

3. Ejecútalo:
   ```bash
   python codigo/consumir_api.py
   ```

## Opción B · JavaScript en el navegador

No necesitas instalar nada.

1. Abre tu navegador, presiona **F12** y entra a la pestaña **Console**.
2. Pega este código y presiona Enter:

   ```javascript
   const URL = "https://jsonplaceholder.typicode.com";

   // GET: traer las publicaciones del usuario 1
   const respuesta = await fetch(`${URL}/posts?userId=1`);
   console.log("Código:", respuesta.status);
   const publicaciones = await respuesta.json();
   console.log("Publicaciones del usuario 1:", publicaciones.length);

   // POST: crear una publicación
   const creada = await fetch(`${URL}/posts`, {
     method: "POST",
     headers: { "Content-Type": "application/json" },
     body: JSON.stringify({ title: "Desde JavaScript", body: "Mi primer POST con código", userId: 1 })
   });
   console.log("Código:", creada.status, "| id asignado:", (await creada.json()).id);
   ```

3. Guarda ese mismo código en `codigo/consumir_api.js` dentro de `mi-practica-apis`.

> [!NOTE]
> Si el navegador te pide escribir `allow pasting` antes de pegar código en la
> consola, escríbelo: es una protección para que nadie te engañe con código malicioso.

## Lo que cambia y lo que no

| curl | Python | JavaScript |
|---|---|---|
| `curl URL` | `requests.get(URL)` | `fetch(URL)` |
| `-X POST -d @datos.json` | `requests.post(URL, json=datos)` | `fetch(URL, { method: "POST", body })` |
| `-H "Nombre: valor"` | `headers={"Nombre": "valor"}` | `headers: { "Nombre": "valor" }` |
| Ves el JSON en pantalla | `respuesta.json()` | `await respuesta.json()` |

La API es la misma; solo cambia la herramienta. Por eso lo más importante del
curso son los módulos 02 a 07.

## ✏️ Ejercicio

1. Elige Python o JavaScript y corre el ejemplo.
2. Modifícalo para que también traiga **un usuario** (`/users/1`) e imprima su `name`.
3. Guarda tu código en `codigo/` (`consumir_api.py` o `consumir_api.js`) y súbelo:
   ```bash
   git add .
   git commit -m "Módulo 08: consumir una API con código"
   git push
   ```

## ¿Qué sigue?

Para probar APIs sin escribir código y con pruebas automáticas, sigue con el curso
[**aprende-postman**](https://github.com/git-master-utn/aprende-postman).

## 🔎 Evidencia para el reto final

> [!IMPORTANT]
> En la carpeta `codigo/` debe haber un archivo `.py` o `.js` que haga peticiones
> a JSONPlaceholder o a Postman Echo.

> [!TIP]
> **¿Ya quedó bien?** Haz `git push` y comenta `/revisar` en tu Issue de avance.
> Si todavía no lo tienes, ábrelo aquí: [📈 Revisar mi avance](https://github.com/git-master-utn/aprende-apis/issues/new?template=revisar-avance.md&title=Revisar+mi+avance).

## ✅ Antes de continuar

- [ ] Hice un GET y un POST desde código
- [ ] Entiendo que curl, Python y JavaScript hablan con la misma API
- [ ] Mi código está en `codigo/` y subido

---

[⬅️ Anterior: 07 · Diseñar una API](../07-disenar-una-api/) · [🏠 Inicio](../README.md) · [Siguiente: 🏆 Reto final ➡️](../reto-final/)
