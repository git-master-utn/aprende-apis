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

1. En tu carpeta `mi-practica-apis`, crea el archivo `datos/mi-perfil.json`
   (con el Bloc de notas o VS Code) con **tus** datos y **exactamente** estos campos:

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

   | Campo | Tipo que debe tener |
   |---|---|
   | `nombre` | Texto |
   | `carrera` | Texto |
   | `cuatrimestre` | Número |
   | `activo` | Booleano |
   | `materias` | Lista con **al menos 3** textos |
   | `contacto` | Objeto con el campo `github` |

2. Valídalo en <https://jsonlint.com>.
3. Súbelo:
   ```bash
   git add .
   git commit -m "Módulo 03: mi perfil en JSON"
   git push
   ```

> [!WARNING]
> Tu repo es público. **No pongas** teléfono, dirección, CURP ni nada privado:
> solo los campos de la tabla.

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
