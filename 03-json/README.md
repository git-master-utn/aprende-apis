<img src="../img/03.svg" width="90" align="right" alt="">

# 03 · JSON

**Objetivo:** leer y escribir JSON, el formato en el que hablan casi todas las APIs.

## ¿Qué es JSON?

**JSON** (*JavaScript Object Notation*) es una forma de escribir datos que
entienden las personas y casi cualquier lenguaje de programación. Es texto
plano, así que se puede guardar en un archivo `.json`.

```json
{
  "nombre": "Ana López",
  "carrera": "Redes Inteligentes y Ciberseguridad",
  "cuatrimestre": 9,
  "activo": true,
  "materias": ["Redes", "Cómputo en la nube", "Ciberseguridad"],
  "contacto": {
    "github": "ana-lopez"
  }
}
```

## Los tipos de datos

| Tipo | Ejemplo | Regla |
|---|---|---|
| **Texto** (*string*) | `"Ana López"` | Siempre con **comillas dobles** |
| **Número** | `9`, `3.5`, `-2` | Sin comillas |
| **Booleano** | `true`, `false` | En minúsculas y sin comillas |
| **Nulo** | `null` | Significa "sin valor" |
| **Lista** (*array*) | `["Redes", "Nube"]` | Entre **corchetes** `[ ]`, separados por comas |
| **Objeto** | `{ "github": "ana" }` | Entre **llaves** `{ }`, con pares `"nombre": valor` |

```mermaid
flowchart TD
    O["{ } Objeto"] --> T["Texto: nombre, carrera"]
    O --> N["Número: cuatrimestre"]
    O --> B["Booleano: activo"]
    O --> L["[ ] Lista: materias"]
    O --> S["{ } Objeto dentro: contacto"]
```

## Listas de objetos

Lo más común en una API: una lista donde cada elemento es un objeto.

```json
[
  { "id": 1, "titulo": "Primera publicación" },
  { "id": 2, "titulo": "Segunda publicación" }
]
```

Compruébalo: `curl -s https://jsonplaceholder.typicode.com/users` regresa una
lista de 10 usuarios, cada uno con objetos dentro (`address`, `company`).

## Los errores más comunes

| ❌ Mal | ✅ Bien | Por qué |
|---|---|---|
| `{ 'nombre': 'Ana' }` | `{ "nombre": "Ana" }` | Solo se valen **comillas dobles** |
| `{ nombre: "Ana" }` | `{ "nombre": "Ana" }` | Los nombres también llevan comillas |
| `{ "a": 1, "b": 2, }` | `{ "a": 1, "b": 2 }` | **Sin coma** después del último elemento |
| `{ "activo": True }` | `{ "activo": true }` | `true` y `false` van en minúsculas |
| `{ "edad": "21" }` | `{ "edad": 21 }` | Si es número, va sin comillas |

> [!TIP]
> Para revisar si tu JSON está bien escrito, pégalo en <https://jsonlint.com> y
> da clic en **Validate JSON**. Si usas VS Code, también te marca los errores en rojo.

## ✏️ Ejercicio

Vas a crear el archivo `datos/mi-perfil.json` con **tus** datos. Elige **una** de
las dos formas.

### Forma A · Desde Git Bash con el Bloc de notas (recomendada)

**1. 💻 Abre el archivo nuevo** (dentro de `~/Downloads/mi-practica-apis`):

```bash
cd datos
notepad mi-perfil.json
```

Windows pregunta *"¿Desea crear un archivo nuevo?"*: da clic en **Sí**.

**2. 📝 Escribe tu perfil.** Copia esta plantilla en el Bloc de notas y cambia los
valores por los tuyos. **No cambies los nombres de los campos:**

```json
{
  "nombre": "Tu Nombre",
  "carrera": "Tu carrera",
  "cuatrimestre": 9,
  "activo": true,
  "materias": ["Materia 1", "Materia 2", "Materia 3"],
  "contacto": {
    "github": "TU-USUARIO"
  }
}
```

**3. Guarda con Ctrl + S.** Todavía no cierres el Bloc de notas.

**4. Valídalo:** 📝 en el Bloc de notas selecciona todo (**Ctrl + A**) y cópialo
(**Ctrl + C**). 🌐 Abre <https://jsonlint.com>, pégalo (**Ctrl + V**) y da clic en
**Validate JSON**.

✔️ Debe decir **Valid JSON**. Si marca un error, corrígelo en el Bloc de notas,
guarda otra vez con **Ctrl + S** y vuelve a validar. Cuando salga bien, cierra el
Bloc de notas.

**5. 💻 Regresa a la carpeta principal y revisa el archivo:**

```bash
cd ..
cat datos/mi-perfil.json
```

✔️ Debe mostrar tu perfil. Si sale `No such file or directory`, el archivo no se
guardó con ese nombre: repite desde el paso 1.

**6. 💻 Súbelo:**

```bash
git add datos/mi-perfil.json
git commit -m "Módulo 03: mi perfil en JSON"
git push
```

### Forma B · Desde la página de GitHub

1. 🌐 Abre `github.com/TU-USUARIO/mi-practica-apis`.
2. Clic en **Add file** → **Create new file**.
3. En el nombre escribe `datos/mi-perfil.json`. Al escribir la `/`, GitHub crea la carpeta `datos`.
4. Pega la plantilla de arriba en el recuadro grande y cambia los valores por los tuyos.
5. Clic en el botón verde **Commit changes** (arriba a la derecha).
6. En la ventana que aparece, deja todo igual y da clic otra vez en **Commit changes**.
7. 💻 **Muy importante:** baja el archivo a tu computadora para que no choque con
   tus siguientes ejercicios:

   ```bash
   git pull --no-edit
   ```

### Los campos que revisa el robot

| Campo | Tipo que debe tener | Ejemplo |
|---|---|---|
| `nombre` | Texto | `"Ana López"` |
| `carrera` | Texto | `"Redes Inteligentes y Ciberseguridad"` |
| `cuatrimestre` | Número (sin comillas) | `9` |
| `activo` | Booleano (sin comillas) | `true` |
| `materias` | Lista con **al menos 3** textos | `["Redes", "Nube", "Seguridad"]` |
| `contacto` | Objeto con el campo `github` | `{ "github": "ana-lopez" }` |

> [!WARNING]
> Tu repo es público. **No pongas** teléfono, dirección, CURP ni nada privado:
> solo los campos de la tabla.

✔️ **Resultado esperado:** 🌐 en tu repo aparece la carpeta `datos` con
`mi-perfil.json`, y al abrirlo se ven tus datos.

## 🔎 Evidencia para el reto final

> [!IMPORTANT]
> `datos/mi-perfil.json` debe ser JSON válido y tener los 6 campos con el tipo correcto.

> [!TIP]
> **¿Ya quedó bien?** Haz `git push` y comenta `/revisar` en tu Issue de avance.
> Si todavía no lo tienes, ábrelo aquí: [📈 Revisar mi avance](https://github.com/git-master-utn/aprende-apis/issues/new?template=revisar-avance.md&title=Revisar+mi+avance).

## ✅ Antes de continuar

- [ ] Conozco los 6 tipos de datos de JSON
- [ ] Sé reconocer los errores más comunes
- [ ] Mi `datos/mi-perfil.json` está validado y subido

---

[⬅️ Anterior: 02 · HTTP](../02-http/) · [🏠 Inicio](../README.md) · [Siguiente: 04 · REST y CRUD ➡️](../04-rest-y-crud/)
