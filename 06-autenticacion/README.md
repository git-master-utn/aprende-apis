<img src="../img/06.svg" width="90" align="right" alt="">

# 06 · Autenticación y seguridad

**Objetivo:** entender cómo una API sabe quién eres y cómo proteger tus llaves.

## ¿Por qué autenticarse?

Una API pública de clima puede atender a cualquiera, pero la API de tu banco
necesita saber **quién eres** antes de mostrarte tu saldo. Hay dos preguntas:

| Pregunta | Nombre | Si falla responde |
|---|---|:-:|
| ¿Quién eres? | **Autenticación** | `401` Unauthorized |
| ¿Tienes permiso para esto? | **Autorización** | `403` Forbidden |

## Las formas más comunes

| Método | Cómo se manda | Dónde lo verás |
|---|---|---|
| **API key** | Una llave en un header (`X-API-Key: ...`) o en la URL (`?api_key=...`) | APIs públicas con registro: clima, mapas |
| **Basic** | Usuario y contraseña en el header `Authorization: Basic ...` | Sistemas internos, routers, pruebas |
| **Bearer token** | Un token en `Authorization: Bearer ...` | Casi todas las apps modernas |
| **OAuth 2.0** | Otra app te da un token después de que aceptas | "Iniciar sesión con Google" |

```mermaid
sequenceDiagram
    participant C as 💻 Cliente
    participant A as 🔐 API
    C->>A: POST /login (usuario y contraseña)
    A-->>C: 200 OK + token
    C->>A: GET /mi-perfil + Authorization: Bearer token
    A-->>C: 200 OK + tus datos
```

> [!WARNING]
> **Basic no cifra nada.** Solo convierte `usuario:contraseña` a *Base64*, que
> cualquiera puede revertir. Por eso siempre se usa con **HTTPS**, nunca con `http`.

## Práctica con Postman Echo

Postman Echo tiene una ruta de prueba con usuario `postman` y contraseña `password`.

**Sin credenciales:**

```bash
curl -s -i https://postman-echo.com/basic-auth
```

Responde **`401`**: no sabe quién eres.

**Con credenciales** (`-u usuario:contraseña`):

```bash
curl -s -u postman:password https://postman-echo.com/basic-auth
```

Responde `{"authenticated": true}`.

Mira qué mandó curl realmente:

```bash
curl -s -v -u postman:password https://postman-echo.com/basic-auth 2>&1 | grep -i authorization
```

Verás `Authorization: Basic cG9zdG1hbjpwYXNzd29yZA==`, que es solo `postman:password` en Base64.

## 🚨 Nunca subas tus llaves a GitHub

Es uno de los errores de seguridad más comunes: alguien sube una API key o una
contraseña a un repo público y en minutos la usan otras personas, hay bots que
buscan llaves en GitHub todo el día.

**La solución:** guarda tus llaves en un archivo `.env` y dile a Git que lo ignore.

```mermaid
flowchart TD
    E["🔑 .env<br/>API_KEY=..."] --> G{"¿Está en .gitignore?"}
    G -- "Sí" --> OK["✅ Se queda solo<br/>en tu computadora"]
    G -- "No" --> MAL["❌ Se sube a GitHub<br/>y cualquiera la ve"]
```

> [!IMPORTANT]
> Si alguna vez subes una llave por error, **borrarla del archivo no basta**:
> queda en el historial de commits. Hay que **revocarla** en el sitio que te la
> dio y generar una nueva.

## ✏️ Ejercicio

💻 En Git Bash, dentro de `~/Downloads/mi-practica-apis`.

**1. Guarda la respuesta autenticada:**

```bash
curl -s -u postman:password https://postman-echo.com/basic-auth -o respuestas/basic-auth.json
cat respuestas/basic-auth.json
```

✔️ Debe mostrar `{"authenticated":true}`.

**2. Crea un `.env` con una llave de mentira y protégelo:**

```bash
echo "API_KEY=esta-llave-es-de-practica" > .env
echo ".env" >> .gitignore
git status
```

✔️ En `git status` debe aparecer `.gitignore` (en rojo), pero **no** `.env`. Si
aparece `.env`, no sigas: revisa con `cat .gitignore` que diga `.env`.

**3. Sube tus cambios:**

```bash
git add .
git commit -m "Módulo 06: autenticación y .gitignore"
git push
```

✔️ **Resultado esperado:** 🌐 en tu repo aparecen `.gitignore` y
`respuestas/basic-auth.json`, y **no** aparece ningún archivo `.env`.

## 🔎 Evidencia para el reto final

> [!IMPORTANT]
> `respuestas/basic-auth.json` debe decir `"authenticated": true`, tu `.gitignore`
> debe incluir `.env` y **no** debe haber ningún archivo `.env` en tu repo.

> [!TIP]
> **¿Ya quedó bien?** Haz `git push` y comenta `/revisar` en tu Issue de avance.
> Si todavía no lo tienes, ábrelo aquí: [📈 Revisar mi avance](https://github.com/git-master-utn/aprende-apis/issues/new?template=revisar-avance.md&title=Revisar+mi+avance).

## ✅ Antes de continuar

- [ ] Sé la diferencia entre `401` y `403`
- [ ] Conozco API key, Basic, Bearer y OAuth
- [ ] Sé que Basic sin HTTPS es inseguro
- [ ] Mi `.env` está en `.gitignore` y no se subió

---

[⬅️ Anterior: 05 · Parámetros y headers](../05-parametros-y-headers/) · [🏠 Inicio](../README.md) · [Siguiente: 07 · Diseñar una API ➡️](../07-disenar-una-api/)
