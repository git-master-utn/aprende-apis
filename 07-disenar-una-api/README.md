<img src="../img/07.svg" width="90" align="right" alt="">

# 07 · Diseñar una API

**Objetivo:** pensar como quien construye una API y documentar la tuya.

## Las reglas de una buena API REST

| Regla | ✅ Bien | ❌ Mal |
|---|---|---|
| Usa **sustantivos**, no verbos | `GET /alumnos` | `GET /obtenerAlumnos` |
| Usa el **plural** | `/alumnos/7` | `/alumno/7` |
| La **acción** la dice el método | `DELETE /alumnos/7` | `POST /borrarAlumno?id=7` |
| **Anida** recursos relacionados | `/alumnos/7/calificaciones` | `/calificacionesDeAlumno?id=7` |
| Usa **minúsculas y guiones** | `/grupos-escolares` | `/Grupos_Escolares` |
| Responde el **código correcto** | `201` al crear, `404` si no existe | `200` para todo |
| **Versiona** la API | `/v1/alumnos` | Cambiar todo sin avisar |

## Respuestas de error claras

Cuando algo falla, además del código, regresa un JSON que explique qué pasó:

```json
{
  "error": "No encontrado",
  "mensaje": "No existe un alumno con id 99",
  "codigo": 404
}
```

## Paginación

Si hay miles de registros, no se regresan todos de un jalón:

```
GET /v1/alumnos?pagina=2&limite=20
```

JSONPlaceholder usa `_page` y `_limit`. Pruébalo:
`curl -s "https://jsonplaceholder.typicode.com/posts?_page=1&_limit=3"`.

## Documentar tu API

Una API sin documentación nadie la sabe usar. Lo mínimo es una tabla con cada
endpoint. Las empresas usan un estándar llamado **OpenAPI** (antes *Swagger*),
que genera páginas de documentación interactivas.

```mermaid
flowchart LR
    D["📄 Documentación<br/>de la API"] --> F["Frontend<br/>sabe qué pedir"]
    D --> M["App móvil<br/>sabe qué pedir"]
    D --> T["Testers<br/>saben qué probar"]
```

## ✏️ Ejercicio

Diseña la API de un sistema que conozcas: una **biblioteca escolar**, la
**tienda de la escuela**, el **inventario del laboratorio** o algo tuyo.

**1. 💻 Crea el archivo** (dentro de `~/Downloads/mi-practica-apis`):

```bash
cd diseno
notepad mi-api.md
```

Windows pregunta *"¿Desea crear un archivo nuevo?"*: da clic en **Sí**.

**2. 📝 Escribe tu diseño.** Copia esta plantilla en el Bloc de notas y cámbiala
por **tus** recursos. Debe usar **GET, POST, PUT y DELETE** e indicar los
**códigos de estado**:

~~~markdown
# API de la biblioteca escolar

Dirección base: `https://api.biblioteca-utn.mx/v1`

## Endpoints

| Método | Ruta | Qué hace | Body | Respuesta correcta | Errores |
|---|---|---|---|---|---|
| GET | /libros | Lista todos los libros | — | 200 | — |
| GET | /libros/{id} | Trae un libro | — | 200 | 404 |
| POST | /libros | Registra un libro | JSON del libro | 201 | 400 |
| PUT | /libros/{id} | Reemplaza un libro | JSON del libro | 200 | 400, 404 |
| DELETE | /libros/{id} | Da de baja un libro | — | 204 | 404 |
| GET | /alumnos/{id}/prestamos | Préstamos de un alumno | — | 200 | 404 |

## Ejemplo de un libro

```json
{
  "id": 1,
  "titulo": "Redes de computadoras",
  "autor": "Andrew S. Tanenbaum",
  "disponible": true
}
```
~~~

Guarda con **Ctrl + S** y cierra el Bloc de notas.

**3. 💻 Revisa que cumpla las reglas** de la tabla de arriba y súbelo:

```bash
cd ..
git add diseno/mi-api.md
git commit -m "Módulo 07: diseño de mi API"
git push
```

✔️ **Resultado esperado:** 🌐 en tu repo, al abrir `diseno/mi-api.md` se ve tu
tabla de endpoints con formato de tabla.

## 🔎 Evidencia para el reto final

> [!IMPORTANT]
> `diseno/mi-api.md` debe tener una tabla de endpoints que use **GET, POST, PUT y
> DELETE** e indique **al menos dos códigos de estado** distintos.

> [!TIP]
> **¿Ya quedó bien?** Haz `git push` y comenta `/revisar` en tu Issue de avance.
> Si todavía no lo tienes, ábrelo aquí: [📈 Revisar mi avance](https://github.com/git-master-utn/aprende-apis/issues/new?template=revisar-avance.md&title=Revisar+mi+avance).

## ✅ Antes de continuar

- [ ] Sé las reglas para nombrar rutas en REST
- [ ] Sé qué código responder en cada caso
- [ ] Mi `diseno/mi-api.md` está subido

---

[⬅️ Anterior: 06 · Autenticación](../06-autenticacion/) · [🏠 Inicio](../README.md) · [Siguiente: 08 · Consumir con código ➡️](../08-consumir-con-codigo/)
