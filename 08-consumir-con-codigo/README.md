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

**1. Instala Python** desde <https://www.python.org/downloads/>. En la primera
pantalla del instalador marca la casilla **Add python.exe to PATH** y luego
**Install Now**. Al terminar, **cierra Git Bash y ábrelo otra vez**.

**2. 💻 Comprueba que quedó:**

```bash
py --version
```

✔️ Debe responder algo como `Python 3.13.0`. Si dice `command not found`, prueba
con `python --version`. En los siguientes pasos usa el que te haya funcionado
(`py` o `python`).

**3. 💻 Instala la librería `requests`:**

```bash
py -m pip install requests
```

✔️ Termina con `Successfully installed requests...` (o `Requirement already satisfied`).

**4. 💻 Crea el archivo del programa** (dentro de `~/Downloads/mi-practica-apis`):

```bash
cd codigo
notepad consumir_api.py
```

Windows pregunta *"¿Desea crear un archivo nuevo?"*: da clic en **Sí**.

**5. 📝 Pega este código** en el Bloc de notas, guarda con **Ctrl + S** y ciérralo:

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

**6. 💻 Ejecútalo:**

```bash
cd ..
py codigo/consumir_api.py
```

✔️ **Resultado esperado:**

```text
Código: 200
Publicaciones del usuario 1: 10
- sunt aut facere repellat provident ...
- qui est esse
- ea molestias quasi exercitationem ...
Código: 201 | id asignado: 101
```

## Opción B · JavaScript en el navegador

No necesitas instalar nada.

**1. 🌐 Abre la consola:** en Chrome o Edge entra a <https://jsonplaceholder.typicode.com>,
presiona **F12** y da clic en la pestaña **Console**.

**2. Pega este código** y presiona **Enter**:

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

> [!NOTE]
> Si el navegador te pide escribir `allow pasting` antes de pegar código en la
> consola, escríbelo y presiona Enter: es una protección para que nadie te
> engañe con código malicioso. Luego pega el código otra vez.

✔️ Debe mostrar `Código: 200`, `Publicaciones del usuario 1: 10` y
`Código: 201 | id asignado: 101`.

**3. 💻 Guarda ese mismo código en tu repo** (dentro de `~/Downloads/mi-practica-apis`):

```bash
cd codigo
notepad consumir_api.js
```

Da clic en **Sí** para crear el archivo, 📝 pega el mismo código, guarda con
**Ctrl + S**, cierra el Bloc de notas y regresa:

```bash
cd ..
```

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

1. Elige Python o JavaScript y corre el ejemplo como dice arriba.
2. Modifícalo para que también traiga **un usuario** (`/users/1`) e imprima su `name`.
   Pista para Python: `requests.get(f"{URL}/users/1").json()["name"]`.
3. 💻 Súbelo:

   ```bash
   git add codigo
   git commit -m "Módulo 08: consumir una API con código"
   git push
   ```

✔️ **Resultado esperado:** 🌐 en tu repo aparece la carpeta `codigo` con
`consumir_api.py` o `consumir_api.js`.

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
