# 🏆 Reto final

**Objetivo:** demostrar que completaste **todo el curso**. Un robot revisa los
archivos que guardaste en cada módulo.

> [!IMPORTANT]
> Haz este reto **al final**, cuando ya hayas subido a tu repo `mi-practica-apis`
> los archivos de los módulos 02 al 08. Si te saltaste algo, el robot te lo va a decir.

> [!TIP]
> **Antes de mandar tu Pull Request**, revisa que vayas en 10 / 10 con tu Issue
> [📈 Revisar mi avance](https://github.com/git-master-utn/aprende-apis/issues/new?template=revisar-avance.md&title=Revisar+mi+avance).

## ✅ Requisitos antes de empezar

Todo se revisa en **tu** repositorio `mi-practica-apis`. Debe ser **público**,
llamarse **exactamente** así y tener cada archivo **con el nombre y en la carpeta exactos**.

| Módulo | Archivo | Qué revisa el robot | Puntos |
|:-:|---|---|:-:|
| [02](../02-http/) | `respuestas/get-post.json` | Es una publicación en JSON con `id` y `title` | 1 |
| [02](../02-http/) | `respuestas/404.txt` | Tiene el código `404` | 0.5 |
| [03](../03-json/) | `datos/mi-perfil.json` | JSON válido con los 6 campos y sus tipos | 1.5 |
| [04](../04-rest-y-crud/) | `respuestas/post.json` | Respuesta del POST con `"id": 101` y un `title` | 1.5 |
| [05](../05-parametros-y-headers/) | `respuestas/filtro.json` | Lista con solo publicaciones del usuario 1 | 1 |
| [05](../05-parametros-y-headers/) | `respuestas/headers.json` | El header `x-alumno` tiene **tu** usuario de GitHub | 1 |
| [06](../06-autenticacion/) | `respuestas/basic-auth.json` | Dice `"authenticated": true` | 1 |
| [06](../06-autenticacion/) | `.gitignore` | Incluye `.env` y no subiste ningún `.env` | 1 |
| [07](../07-disenar-una-api/) | `diseno/mi-api.md` | Usa GET, POST, PUT y DELETE y al menos 2 códigos de estado | 1 |
| [08](../08-consumir-con-codigo/) | `codigo/*.py` o `codigo/*.js` | Código que hace peticiones a una de las APIs del curso | 0.5 |
| | | **Total** | **10** |

Lo que más cuesta (JSON y CRUD) vale más. El módulo 01 se evalúa en clase.

## Pasos

```mermaid
flowchart TD
    A["1️⃣ Abre alumnos.md en este repo<br/>y da clic en el lápiz ✏️"]
    B["2️⃣ Acepta hacer el fork<br/>y agrega tu fila al final"]
    C["3️⃣ Propose changes<br/>y Create pull request"]
    D["4️⃣ 🤖 El robot revisa<br/>tu mi-practica-apis"]
    E["5️⃣ 🎉 Si sacas 10/10<br/>apareces en la lista"]
    A --> B --> C --> D --> E
```

**1.** Inicia sesión en GitHub con **tu** cuenta (revisa el avatar).

**2.** Abre [`reto-final/alumnos.md`](alumnos.md) en
[git-master-utn/aprende-apis](https://github.com/git-master-utn/aprende-apis) y da
clic en el **lápiz** ✏️. GitHub te ofrece hacer un fork: acéptalo (**Fork this repository**).

**3.** Agrega **una fila al final de la tabla** con tus datos. El usuario debe ser **el tuyo**:

```
| Tu Nombre | [@TU-USUARIO](https://github.com/TU-USUARIO) | IRIC911-M | 2026-11-26 |
```

**4.** **Commit changes** → **Propose changes** → **Create pull request**. En el
título escribe `Reto final: Tu Nombre`, llena la lista de la descripción →
**Create pull request**.

## 🤖 ¿Qué pasa después?

En un minuto aparece un **comentario automático** en tu Pull Request con tu
**calificación sobre 10** y una tabla: ✅ lo que ya cumpliste y ❌ lo que te falta.

- Si todo sale en ✅ (10 / 10), el robot **te agrega solo a la [lista de alumnos](alumnos.md)**
  y cierra tu Pull Request con un mensaje de felicitación. Que se cierre es normal:
  tu fila ya quedó en la lista.
- Si algo sale en ❌, ve al módulo indicado, corrige el archivo en tu
  `mi-practica-apis` y súbelo con `git push`. Después **edita la descripción de tu Pull Request** para que el robot vuelva a revisar: en tu PR, en el primer recuadro (el tuyo), da clic en **⋯** → **Edit**, agrega un espacio al final y da clic en **Update comment**. **No abras otro PR.**

## Si el robot marca algo en rojo

| El robot dice... | Por qué pasa | Cómo se arregla |
|---|---|---|
| Repo `TU-USUARIO/mi-practica-apis`: **No existe, es privado o tiene otro nombre** | No creaste el repo, tiene otro nombre, es privado o lo hiciste con otra cuenta | Revisa `github.com/TU-USUARIO?tab=repositories`. Renómbralo en **Settings → Repository name** o cámbialo a **Public**. Si no existe, haz el paso 0 del [módulo 02](../02-http/) |
| **No encontré el archivo** | El archivo no está, tiene otro nombre o está en otra carpeta | Compara el nombre **letra por letra** con la tabla de requisitos, revisa que esté en la carpeta correcta y que hayas hecho `git push` |
| **No es JSON válido** | El archivo está vacío o tiene un error de escritura | Repite el comando del módulo. Si lo escribiste a mano, valídalo en <https://jsonlint.com> |
| `mi-perfil.json`: **falta un campo o tiene otro tipo** | Falta un campo, se llama distinto o tiene otro tipo (por ejemplo `"9"` en vez de `9`) | Revisa la tabla de campos del [módulo 03](../03-json/) |
| `post.json`: **no tiene `"id": 101`** | Guardaste otra petición o el POST falló | Repite el POST del [módulo 04](../04-rest-y-crud/) con `-d @datos/nueva-publicacion.json` |
| `filtro.json`: **trae publicaciones de otros usuarios** | Pusiste la URL sin comillas o sin `?userId=1` | Repite el comando con la URL **entre comillas** ([módulo 05](../05-parametros-y-headers/)) |
| `headers.json`: **`x-alumno` no tiene tu usuario** | Escribiste otro valor en el header o se te olvidó cambiar `TU-USUARIO` | Repite el comando con **tu** usuario de GitHub |
| `basic-auth.json`: **no dice `authenticated: true`** | Faltó `-u postman:password` | Repite el comando del [módulo 06](../06-autenticacion/) |
| **`.gitignore` no incluye `.env`** o **subiste un `.env`** | No agregaste `.env` a `.gitignore`, o lo agregaste después de subirlo | Agrega `.env` a `.gitignore`. Si ya se subió: `git rm --cached .env`, `git commit` y `git push` |
| `mi-api.md`: **faltan métodos o códigos** | Tu tabla no usa los 4 métodos o no indica códigos de estado | Completa tu tabla con la plantilla del [módulo 07](../07-disenar-una-api/) |
| **No encontré código en `codigo/`** | No subiste tu `.py` o `.js`, o no llama a las APIs del curso | Guarda tu código del [módulo 08](../08-consumir-con-codigo/) en `codigo/` y haz `git push` |
| **Solo debes modificar `reto-final/alumnos.md`** | Cambiaste otros archivos del curso | Cierra tu PR, borra tu fork y vuelve a hacer el reto agregando **solo** tu fila |
| **Debes agregar exactamente una fila** | Agregaste más de una fila o la de otra persona | Cada quien manda su propio PR con **una sola** fila |
| **No borres ni cambies las filas de tus compañeros** | Modificaste filas que ya estaban | Deja la tabla como estaba y agrega tu fila **al final** |
| **El usuario de tu fila debe ser el tuyo** | Escribiste mal tu usuario | Corrígelo: debe ser el de la cuenta que mandó el PR |
| **Tu fila debe tener las 4 columnas llenas** | Falta un dato | Llena Nombre, Usuario, Grupo y Fecha |

> [!TIP]
> El robot revisa lo que está **en GitHub**, no en tu computadora. Después de
> corregir algo, siempre haz `git add`, `git commit` y `git push`.

> [!NOTE]
> Si ya revisaste todo y estás seguro de que el robot se equivoca, abre un
> [Issue](https://github.com/git-master-utn/aprende-apis/issues/new) con el enlace
> a tu Pull Request y una captura. Si la tabla del robot se ve desacomodada,
> desactiva la traducción del navegador.

## Reglas

- Solo modifica `reto-final/alumnos.md`.
- Agrega **una sola fila** y no borres las de tus compañeros.
- Usa tu propio usuario en la fila.

---

[⬅️ Anterior: 08 · Consumir con código](../08-consumir-con-codigo/) · [🏠 Inicio](../README.md)
