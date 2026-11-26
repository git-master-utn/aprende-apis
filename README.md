<p align="center">
  <img src="img/banner.svg" alt="Aprende APIs" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Nivel-Principiante-3fb950" alt="Nivel: principiante">
  <img src="https://img.shields.io/badge/M%C3%B3dulos-8-2f81f7" alt="8 módulos">
  <img src="https://img.shields.io/badge/Idioma-Espa%C3%B1ol-a371f7" alt="Idioma: español">
  <img src="https://img.shields.io/badge/Incluye-Reto%20final-f0883e" alt="Incluye reto final">
</p>

# 👋 Bienvenido

Este repositorio es un **curso práctico para entender qué es una API y cómo
funciona**: HTTP, métodos, códigos de estado, JSON, parámetros, headers,
autenticación y cómo diseñar tu propia API.

No necesitas saber programar. Todo se practica con **curl** desde Git Bash, la
misma terminal que usaste en el curso de GitHub.

> [!NOTE]
> **Este curso es el segundo de la serie:**
> [aprende-github](https://github.com/git-master-utn/aprende-github) →
> **aprende-apis** →
> [aprende-postman](https://github.com/git-master-utn/aprende-postman).
> Necesitas saber hacer `git add`, `commit` y `push`.

## 🤖 Antes de empezar: un robot revisa tu trabajo

Este curso **no se aprueba solo con el último paso**. Cada ejercicio guarda un
archivo en tu repositorio de práctica, y cuando mandas el Pull Request del
[reto final](reto-final/), un robot revisa esos archivos. Te deja un comentario
con tu **calificación sobre 10**, lo que cumpliste ✅ y lo que te falta ❌.

```mermaid
flowchart TD
    A["1️⃣ Haces cada ejercicio con curl<br/>y guardas el resultado en mi-practica-apis"]
    B["2️⃣ Subes tus archivos a GitHub<br/>con git push"]
    C["3️⃣ En el fork de aprende-apis<br/>agregas tu fila y mandas un Pull Request"]
    D["4️⃣ 🤖 El robot revisa<br/>tu repo mi-practica-apis"]
    E["5️⃣ 🎉 Si sacas 10/10<br/>apareces en la lista de alumnos"]
    A --> B --> C --> D --> E
```

> [!IMPORTANT]
> **Las 3 reglas para que el robot te apruebe:**
> 1. Crea en **tu** cuenta de GitHub un repo **público** llamado **exactamente** `mi-practica-apis` (módulo 02).
> 2. Guarda cada archivo **con el nombre y en la carpeta exactos** que dice el ejercicio.
> 3. Al final de cada módulo hay una caja **"🔎 Evidencia para el reto final"**: cúmplela y haz `git push` antes de seguir.

> [!TIP]
> ¿El robot te marcó algo en rojo? **No es que esté descompuesto:** te está diciendo
> exactamente qué te falta. Lee la tabla
> [Si el robot marca algo en rojo](reto-final/#si-el-robot-marca-algo-en-rojo),
> arréglalo y pide otra revisión.

## 📈 Revisa tu avance en cualquier momento

No tienes que esperar al final para saber si vas bien. Cuando termines un
ejercicio y hagas `git push`:

1. Abre el Issue **[📈 Revisar mi avance](https://github.com/git-master-utn/aprende-apis/issues/new?template=revisar-avance.md&title=Revisar+mi+avance)** y da clic en **Create** (o *Submit new issue*).
2. En un minuto el robot te contesta con tu **calificación hasta ahora**, una
   tabla de lo que ya está bien ✅ y lo que falta ❌, y **tu siguiente paso**.
3. Cada vez que termines otro ejercicio, escribe en **ese mismo Issue** un
   comentario que diga `/revisar` y el robot vuelve a revisar.

```mermaid
flowchart TD
    A["1️⃣ Terminas un ejercicio<br/>y haces git push"]
    B["2️⃣ Comentas /revisar<br/>en tu Issue de avance"]
    C["3️⃣ 🤖 El robot te dice qué está bien<br/>y cuál es tu siguiente paso"]
    A --> B --> C
```

> [!NOTE]
> Abre **un solo** Issue de avance y úsalo todo el curso. Para entregar, al final
> haz el [reto final](reto-final/).

## 🗺️ Ruta de aprendizaje

```mermaid
flowchart LR
    M1["01<br/>¿Qué es<br/>una API?"] --> M2["02<br/>HTTP"]
    M2 --> M3["03<br/>JSON"]
    M3 --> M4["04<br/>REST<br/>y CRUD"]
    M4 --> M5["05<br/>Parámetros<br/>y headers"]
    M5 --> M6["06<br/>Autenti-<br/>cación"]
    M6 --> M7["07<br/>Diseñar<br/>una API"]
    M7 --> M8["08<br/>Consumir<br/>con código"]
    M8 --> R["🏆<br/>Reto final"]
```

|  | Módulo | Qué vas a aprender | Tiempo |
|:-:|---|---|:-:|
| <img src="img/01.svg" width="44" alt=""> | [**01 · ¿Qué es una API?**](01-que-es-una-api/) | Cliente, servidor, para qué sirven las APIs y qué tipos hay | 20 min |
| <img src="img/02.svg" width="44" alt=""> | [**02 · HTTP**](02-http/) | URL, petición, respuesta, códigos de estado y tus primeros comandos curl | 40 min |
| <img src="img/03.svg" width="44" alt=""> | [**03 · JSON**](03-json/) | Leer y escribir JSON sin errores | 30 min |
| <img src="img/04.svg" width="44" alt=""> | [**04 · REST y CRUD**](04-rest-y-crud/) | Recursos, endpoints y los métodos GET, POST, PUT, PATCH y DELETE | 40 min |
| <img src="img/05.svg" width="44" alt=""> | [**05 · Parámetros y headers**](05-parametros-y-headers/) | Filtrar con parámetros y mandar información en los headers | 30 min |
| <img src="img/06.svg" width="44" alt=""> | [**06 · Autenticación**](06-autenticacion/) | API keys, Basic, tokens, OAuth y cómo no filtrar tus llaves | 40 min |
| <img src="img/07.svg" width="44" alt=""> | [**07 · Diseñar una API**](07-disenar-una-api/) | Buenas prácticas para diseñar y documentar tu propia API | 40 min |
| <img src="img/08.svg" width="44" alt=""> | [**08 · Consumir con código**](08-consumir-con-codigo/) | Llamar una API desde Python o JavaScript | 30 min |
| 🏆 | [**Reto final**](reto-final/) | El robot revisa tu práctica y te agrega a la lista | 15 min |

## 🧪 Las APIs con las que vas a practicar

Son públicas, gratuitas y no necesitan registro:

| API | Dirección | Para qué la usamos |
|---|---|---|
| **JSONPlaceholder** | `https://jsonplaceholder.typicode.com` | Publicaciones, usuarios y comentarios de prueba |
| **Postman Echo** | `https://postman-echo.com` | Te regresa lo que le mandas: ideal para ver headers y autenticación |

> [!NOTE]
> JSONPlaceholder **simula** los cambios: si creas o borras algo, responde como si
> lo hubiera hecho, pero no lo guarda de verdad. Así puedes practicar sin romper nada.

## 🧭 Cómo leer las instrucciones

Cada paso dice **dónde** se hace con un ícono:

| Ícono | Dónde se hace |
|:-:|---|
| 💻 | **Git Bash**: escribe el comando y presiona **Enter** |
| 🌐 | **GitHub**: en el navegador, con **tu** cuenta iniciada |
| 📝 | **Bloc de notas**: escribes o cambias el contenido de un archivo y guardas con **Ctrl + S** |
| ✔️ | **Resultado esperado**: lo que debes ver si todo salió bien |

Escribe los comandos **tal cual**, cambiando solo lo que está en MAYÚSCULAS
(como `TU-USUARIO`). Si algo sale distinto, revisa los
[problemas comunes](cheatsheet.md#-problemas-comunes-en-git-bash).

## 🚀 ¿Cómo usar este repo?

1. Sigue los módulos **en orden**; cada uno usa lo del anterior.
2. **Escribe tú los comandos** en Git Bash. Copiar y pegar sirve, pero teclear enseña más.
3. Haz el **ejercicio** de cada módulo y **sube tus archivos** con `git push`.
4. Ten a la mano el [**cheatsheet**](cheatsheet.md) con curl, métodos, códigos y JSON.
5. Termina con el [**reto final**](reto-final/): el robot revisa que hayas hecho todo.

## 📎 Material de apoyo

- Dirección de este repositorio: <https://github.com/git-master-utn/aprende-apis>
- [Cheatsheet](cheatsheet.md)
- [Lista de alumnos que completaron el curso](reto-final/alumnos.md)
- Curso anterior: [aprende-github](https://github.com/git-master-utn/aprende-github)
- Curso siguiente: [aprende-postman](https://github.com/git-master-utn/aprende-postman)

## 🙌 Créditos

Elaborado por [**Luis Ángel Pérez González**](https://github.com/luisperezglz) como parte de su servicio social en la
División Académica de Telemática de la **Universidad Tecnológica de Nezahualcóyotl**.

Puedes usar y adaptar este material libremente para dar clases.

### Agradecimientos

Gracias a **Juárez Sandoval Paloma Alejandra** por su apoyo en la revisión y las pruebas de este curso.
