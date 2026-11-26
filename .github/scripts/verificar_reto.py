#!/usr/bin/env python3
"""Verificador del curso aprende-apis.

Revisa en el repositorio de práctica de cada alumno (USUARIO/mi-practica-apis)
los archivos que dejan los ejercicios de los módulos 02 a 08.

Modos:
  pr     Revisa el Pull Request del reto final y deja un comentario con el resultado.
  todos  Revisa a todos los alumnos de reto-final/alumnos.md y genera un reporte.
  avance Contesta el Issue "Revisar mi avance" con lo que lleva el alumno.

Solo lee datos públicos con la API de GitHub. No ejecuta código de los alumnos:
sus archivos solo se leen como texto.
"""
import base64
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
REPO_PRACTICA = "mi-practica-apis"
ARCHIVO_LISTA = "reto-final/alumnos.md"
MARCA = "<!-- verificador-reto -->"
URL_CURSO = "https://github.com/git-master-utn/aprende-apis"
ETIQUETAS = {
    True: ("✅ completo", "2da44e", "El alumno completó todos los módulos"),
    False: ("❌ incompleto", "d1242f", "Al alumno le falta evidencia de algún módulo"),
}
URL_AYUDA = URL_CURSO + "/tree/main/reto-final#si-el-robot-marca-algo-en-rojo"

MODULOS = {
    "02": "02-http",
    "03": "03-json",
    "04": "04-rest-y-crud",
    "05": "05-parametros-y-headers",
    "06": "06-autenticacion",
    "07": "07-disenar-una-api",
    "08": "08-consumir-con-codigo",
}


# Evidencias que se revisan, en orden, con sus puntos (suman 10).
# Pesan más lo que más cuesta: escribir JSON a mano y hacer el POST.
EVIDENCIAS = [
    ("02", "`respuestas/get-post.json`: publicación en JSON con `id` y `title`", 1),
    ("02", "`respuestas/404.txt`: respuesta con código `404`", 0.5),
    ("03", "`datos/mi-perfil.json`: JSON válido con los 6 campos y sus tipos", 1.5),
    ("04", "`respuestas/post.json`: respuesta del POST con `id` 101", 1.5),
    ("05", "`respuestas/filtro.json`: solo publicaciones del usuario 1", 1),
    ("05", "`respuestas/headers.json`: header `x-alumno` con tu usuario", 1),
    ("06", "`respuestas/basic-auth.json`: `authenticated: true`", 1),
    ("06", "`.gitignore` incluye `.env` y no subiste ningún `.env`", 1),
    ("07", "`diseno/mi-api.md`: GET, POST, PUT, DELETE y códigos de estado", 1),
    ("08", "Código en `codigo/` que consume una API del curso", 0.5),
]
TOTAL = sum(p for _, _, p in EVIDENCIAS)


def fmt(n):
    return str(int(n)) if float(n).is_integer() else str(n)


def con_puntos(res):
    """Agrega a cada revisión sus puntos: (modulo, descripcion, ok, detalle, puntos)."""
    return [r + (EVIDENCIAS[i][2],) for i, r in enumerate(res)]


def calificacion(res):
    return sum(pts for _, _, ok, _, pts in res if ok)


def api(metodo, ruta, datos=None):
    req = urllib.request.Request(API + ruta, method=metodo)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "verificador-reto-aprende-github")
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    cuerpo = None
    if datos is not None:
        cuerpo = json.dumps(datos).encode()
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, cuerpo, timeout=30) as r:
            texto = r.read().decode()
            return r.status, (json.loads(texto) if texto else None)
    except urllib.error.HTTPError as e:
        return e.code, None


def get(ruta):
    return api("GET", ruta)


def leer_texto(base, ruta, rama):
    st, arch = get(f"{base}/contents/{urllib.parse.quote(ruta)}?ref={rama}")
    if st != 200 or not arch or "content" not in arch:
        return None
    try:
        return base64.b64decode(arch["content"]).decode("utf-8-sig", errors="replace")
    except ValueError:
        return None


def como_json(texto):
    try:
        return json.loads(texto) if texto is not None else None
    except ValueError:
        return None


NO_ESTA = "No encontré el archivo"
NO_JSON = "No es JSON válido"


def revisar(usuario):
    """Devuelve (lista de revisiones, info). Cada revisión: (modulo, descripcion, ok, detalle, puntos)."""
    base = f"/repos/{usuario}/{REPO_PRACTICA}"

    st, repo = get(base)
    if st != 200:
        res = [(m, d, False, "Sin repo de práctica") for m, d, _ in EVIDENCIAS]
        res[0] = ("02", f"Repo público `{usuario}/{REPO_PRACTICA}`", False,
                  "No existe, es privado o tiene otro nombre")
        return con_puntos(res), None
    rama = repo["default_branch"]

    _, arbol = get(f"{base}/git/trees/{rama}?recursive=1")
    rutas = [a["path"] for a in (arbol or {}).get("tree", []) if a.get("type") == "blob"]
    por_minusculas = {r.lower(): r for r in rutas}

    def texto(ruta):
        real = por_minusculas.get(ruta.lower())
        return leer_texto(base, real, rama) if real else None

    def revisar_json(ruta, prueba, ok_msg=""):
        t = texto(ruta)
        if t is None:
            return False, NO_ESTA
        d = como_json(t)
        if d is None:
            return False, NO_JSON
        return prueba(d)

    res = []
    m, d, _ = EVIDENCIAS[0]
    res.append((m, d) + revisar_json("respuestas/get-post.json", lambda x: (
        (True, f"Publicación {x.get('id')}") if isinstance(x, dict) and "id" in x and "title" in x
        else (False, "No trae `id` y `title`: repite el comando del módulo 02"))))

    m, d, _ = EVIDENCIAS[1]
    t = texto("respuestas/404.txt")
    res.append((m, d, t is not None and re.search(r"\b404\b", t) is not None,
                NO_ESTA if t is None else ("" if re.search(r"\b404\b", t) else "No aparece el código 404: usa `-i`")))

    def perfil(x):
        if not isinstance(x, dict):
            return False, "Debe ser un objeto `{ }`"
        es_num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
        reglas = {
            "nombre": lambda v: isinstance(v, str) and v.strip(),
            "carrera": lambda v: isinstance(v, str) and v.strip(),
            "cuatrimestre": es_num,
            "activo": lambda v: isinstance(v, bool),
            "materias": lambda v: isinstance(v, list) and len(v) >= 3 and all(isinstance(i, str) for i in v),
            "contacto": lambda v: isinstance(v, dict) and isinstance(v.get("github"), str) and v["github"].strip(),
        }
        malos = [c for c, ok in reglas.items() if c not in x or not ok(x[c])]
        return (not malos, "Revisa: " + ", ".join(f"`{c}`" for c in malos) if malos else "6 de 6 campos")
    m, d, _ = EVIDENCIAS[2]
    res.append((m, d) + revisar_json("datos/mi-perfil.json", perfil))

    m, d, _ = EVIDENCIAS[3]
    res.append((m, d) + revisar_json("respuestas/post.json", lambda x: (
        (True, f"id {x['id']}") if isinstance(x, dict) and x.get("id") == 101 and isinstance(x.get("title"), str)
        else (False, "No tiene `\"id\": 101` y `title`: repite el POST del módulo 04"))))

    def filtro(x):
        if not isinstance(x, list) or not x:
            return False, "Debe ser una lista con publicaciones"
        otros = [p for p in x if not isinstance(p, dict) or p.get("userId") != 1]
        return (not otros, f"{len(x)} publicaciones" if not otros
                else "Trae publicaciones de otros usuarios: pon la URL entre comillas")
    m, d, _ = EVIDENCIAS[4]
    res.append((m, d) + revisar_json("respuestas/filtro.json", filtro))

    def cabeceras(x):
        h = x.get("headers") if isinstance(x, dict) else None
        if not isinstance(h, dict):
            return False, "No es la respuesta de postman-echo.com/headers"
        valor = next((str(v) for k, v in h.items() if k.lower() == "x-alumno"), None)
        if valor is None:
            return False, "No mandaste el header `X-Alumno`"
        if valor.strip().lower() != usuario.lower():
            return False, f"`x-alumno` dice `{limpiar(valor, 40)}`, debe ser `{usuario}`"
        return True, f"x-alumno: {usuario}"
    m, d, _ = EVIDENCIAS[5]
    res.append((m, d) + revisar_json("respuestas/headers.json", cabeceras))

    m, d, _ = EVIDENCIAS[6]
    res.append((m, d) + revisar_json("respuestas/basic-auth.json", lambda x: (
        (True, "") if isinstance(x, dict) and x.get("authenticated") is True
        else (False, "No dice `authenticated: true`: usa `-u postman:password`"))))

    m, d, _ = EVIDENCIAS[7]
    gi = texto(".gitignore")
    lineas = {l.strip() for l in (gi or "").splitlines()}
    ignora = bool(lineas & {".env", "/.env", ".env*", "*.env", "**/.env"})
    subidos = [r for r in rutas if r.split("/")[-1].lower() == ".env"]
    det = ("No encontré `.gitignore`" if gi is None else
           "Subiste `.env`: usa `git rm --cached .env`" if subidos else
           "" if ignora else "`.gitignore` no incluye `.env`")
    res.append((m, d, ignora and not subidos, det))

    m, d, _ = EVIDENCIAS[8]
    t = texto("diseno/mi-api.md")
    if t is None:
        res.append((m, d, False, NO_ESTA))
    else:
        faltan = [x for x in ("GET", "POST", "PUT", "DELETE") if not re.search(rf"\b{x}\b", t)]
        codigos = set(re.findall(r"(?<![\d.])([1-5]\d\d)(?![\d.])", t))
        det = []
        if faltan:
            det.append("Faltan: " + ", ".join(faltan))
        if len(codigos) < 2:
            det.append("Indica al menos 2 códigos de estado")
        res.append((m, d, not det, " · ".join(det) or f"{len(codigos)} códigos de estado"))

    m, d, _ = EVIDENCIAS[9]
    codigo = [r for r in rutas if r.lower().startswith("codigo/") and r.lower().endswith((".py", ".js"))]
    usa_api = next((r for r in codigo[:10]
                    if re.search(r"jsonplaceholder|postman-echo", texto(r) or "", re.IGNORECASE)), None)
    res.append((m, d, bool(usa_api), f"`{usa_api}`" if usa_api else
                ("Tu código no llama a JSONPlaceholder ni a Postman Echo" if codigo
                 else "No encontré archivos `.py` o `.js` en `codigo/`")))

    info = {"commits": len(rutas), "desde": "", "hasta": ""}
    _, commits = get(f"{base}/commits?sha={rama}&per_page=100")
    fechas = sorted(c["commit"]["author"]["date"][:10] for c in (commits or []))
    if fechas:
        info.update(desde=fechas[0], hasta=fechas[-1])
    return con_puntos(res), info


def tabla_revisiones(res):
    lineas = ["| Módulo | Evidencia | Estado | Puntos | Detalle |", "|:-:|---|:-:|:-:|---|"]
    for mod, desc, ok, det, pts in res:
        enlace = f"[{mod}]({URL_CURSO}/tree/main/{MODULOS[mod]})"
        lineas.append(f"| {enlace} | {desc} | {'✅' if ok else '❌'} | "
                      f"{fmt(pts if ok else 0)} / {fmt(pts)} | {det} |")
    lineas.append(f"| | **Calificación** | | **{fmt(calificacion(res))} / {fmt(TOTAL)}** | |")
    return "\n".join(lineas)


FILA_DEL_PR = {}  # celdas de la última fila revisada, para agregarla a la lista


def revisar_fila(repo, numero, autor):
    """Revisa que el PR solo agregue una fila válida del propio autor."""
    problemas = []
    FILA_DEL_PR.clear()
    _, archivos = get(f"/repos/{repo}/pulls/{numero}/files?per_page=100")
    archivos = archivos or []
    nombres = [a["filename"] for a in archivos]
    otros = [n for n in nombres if n != ARCHIVO_LISTA]
    if otros:
        problemas.append("Solo debes modificar `reto-final/alumnos.md` (también cambiaste: "
                         + ", ".join(f"`{o}`" for o in otros) + ")")
    if ARCHIVO_LISTA not in nombres:
        problemas.append("No agregaste tu fila en `reto-final/alumnos.md`")
        return problemas

    parche = next(a for a in archivos if a["filename"] == ARCHIVO_LISTA).get("patch", "")
    agregadas = [l[1:].strip() for l in parche.splitlines()
                 if l.startswith("+") and not l.startswith("+++")]
    quitadas = [l[1:].strip() for l in parche.splitlines()
                if l.startswith("-") and not l.startswith("---") and l[1:].strip()]
    # Una fila que aparece quitada y agregada igual solo cambió el salto de línea final
    realmente_quitadas = [l for l in quitadas if l not in agregadas]
    filas_nuevas = [l for l in agregadas if l.startswith("|") and l not in quitadas]

    if realmente_quitadas:
        problemas.append("No borres ni cambies las filas de tus compañeros")
    if len(filas_nuevas) != 1:
        problemas.append(f"Debes agregar exactamente una fila (agregaste {len(filas_nuevas)})")
        return problemas

    fila = filas_nuevas[0]
    celdas = [c.strip() for c in fila.strip().strip("|").split("|")]
    if len(celdas) != 4 or not all(celdas):
        problemas.append("Tu fila debe tener las 4 columnas llenas: Nombre | Usuario | Grupo | Fecha")
    m = re.search(r"github\.com/([A-Za-z0-9-]+)", fila) or re.search(r"@([A-Za-z0-9-]+)", fila)
    if not m or m.group(1).lower() != autor.lower():
        problemas.append(f"El usuario de tu fila debe ser el tuyo: `@{autor}`")
    if len(celdas) == 4:
        FILA_DEL_PR.update(nombre=celdas[0], grupo=celdas[2])
    return problemas


def limpiar(texto, largo):
    """Deja solo texto plano en una celda (sin enlaces, HTML ni separadores de tabla)."""
    texto = re.sub(r"<[^>]*>|https?://\S+|www\.\S+", "", texto)
    texto = re.sub(r"[|<>\[\]()`*_~#!\\]", "", texto)
    return " ".join(texto.split())[:largo] or "—"


def agregar_a_lista(repo, autor):
    """Agrega la fila del alumno a reto-final/alumnos.md en main. Devuelve True si quedó en la lista."""
    nombre = limpiar(FILA_DEL_PR.get("nombre", autor), 80)
    grupo = limpiar(FILA_DEL_PR.get("grupo", ""), 20)
    hoy = datetime.now(timezone(timedelta(hours=-6))).strftime("%Y-%m-%d")
    fila = f"| {nombre} | [@{autor}](https://github.com/{autor}) | {grupo} | {hoy} |"
    ruta = f"/repos/{repo}/contents/{ARCHIVO_LISTA}"
    for _ in range(5):  # reintenta si otro alumno se agregó al mismo tiempo
        st, actual = get(ruta)
        if st != 200 or not actual:
            return False
        texto = base64.b64decode(actual["content"]).decode()
        if re.search(rf"github\.com/{re.escape(autor)}\)", texto, re.IGNORECASE):
            return True  # ya estaba
        nuevo = texto.rstrip("\n") + "\n" + fila + "\n"
        st, _ = api("PUT", ruta, {
            "message": f"Agrego a {nombre} (@{autor}) a la lista de alumnos",
            "content": base64.b64encode(nuevo.encode()).decode(),
            "sha": actual["sha"],
        })
        if st in (200, 201):
            return True
        time.sleep(2)
    return False


def modo_pr():
    completo = verificar_pr(os.environ["REPO"], os.environ["PR_NUMBER"], os.environ["PR_AUTHOR"])
    sys.exit(0 if completo else 1)


def verificar_pr(repo, numero, autor, resumen_en_log=True):
    """Revisa un PR, deja (o actualiza) el comentario del robot y dice si está completo."""
    problemas = revisar_fila(repo, numero, autor)
    res, info = revisar(autor)
    completo = not problemas and all(r[2] for r in res)
    en_lista = completo and agregar_a_lista(repo, autor)

    partes = [MARCA, f"## 🔎 Verificación del curso para @{autor}", "",
              f"**Calificación: {fmt(calificacion(res))} / {fmt(TOTAL)}**", ""]
    if completo:
        if en_lista:
            partes.append(f"🎉 **¡Felicidades, terminaste el curso!** Tu repositorio de práctica tiene "
                          f"la evidencia de todos los módulos y ya apareces en la "
                          f"[lista de alumnos]({URL_CURSO}/blob/main/{ARCHIVO_LISTA}). "
                          "Cerré este Pull Request porque ya no hace falta: tu fila ya está en la lista.")
        else:
            partes.append("✅ **Todo completo.** Tu repositorio de práctica tiene la evidencia de "
                          "todos los módulos. No pude agregarte a la lista automáticamente; "
                          "el instructor lo hará a mano.")
    else:
        partes.append("❌ **Todavía falta algo.** Revisa lo que está en rojo, complétalo y "
                      "después **edita la descripción de este Pull Request** para que se vuelva a revisar: "
                      "en el primer recuadro (el tuyo) da clic en **⋯** → **Edit**, agrega un espacio "
                      "al final y da clic en **Update comment**.")
    if problemas:
        partes += ["", "### Tu Pull Request", ""] + [f"- ❌ {p}" for p in problemas]

    pistas = []
    if any(p.startswith("Solo debes modificar") for p in problemas):
        pistas.append("Parece que hiciste los ejercicios **dentro de tu fork del curso**. Los ejercicios "
                      f"van en tu propio repo `{REPO_PRACTICA}`. Cierra este PR, borra tu fork y vuelve a "
                      "hacer el reto final desde un fork nuevo, agregando **solo** tu fila.")
    if any(p.startswith("Debes agregar exactamente una fila") for p in problemas):
        pistas.append("Cada alumno manda **su propio** Pull Request, desde su cuenta, con **una sola** fila.")
    if info is None:
        pistas.append(f"No encontré `{autor}/{REPO_PRACTICA}`. Crea en **tu** cuenta un repo **público** "
                      f"llamado **exactamente** `{REPO_PRACTICA}` y guarda ahí tus ejercicios (paso 0 del módulo 02). "
                      "Si ya lo tienes, revisa que el nombre sea idéntico y que no sea privado.")
    if pistas:
        partes += ["", "### 💡 Pistas", ""] + [f"- {p}" for p in pistas]
    partes += ["", f"### Tu repositorio de práctica: [{autor}/{REPO_PRACTICA}]"
               f"(https://github.com/{autor}/{REPO_PRACTICA})", "", tabla_revisiones(res)]
    if info:
        partes += ["", f"Archivos en tu repo: **{info['commits']}** · "
                       f"subidas entre el **{info['desde']}** y el **{info['hasta']}**"]
    if not completo:
        partes += ["", f"📖 ¿No entiendes algún ❌? Lee **[Si el robot marca algo en rojo]({URL_AYUDA})**. "
                       "Cuando lo arregles, edita la descripción de este PR; **no abras otro**."]
    partes += ["", "<sub>El módulo 01 es teórico y se evalúa en clase.</sub>"]
    cuerpo = "\n".join(partes)

    # Actualiza el comentario anterior del verificador en vez de crear otro
    _, comentarios = get(f"/repos/{repo}/issues/{numero}/comments?per_page=100")
    previo = next((c for c in (comentarios or []) if MARCA in (c.get("body") or "")), None)
    if previo:
        api("PATCH", f"/repos/{repo}/issues/comments/{previo['id']}", {"body": cuerpo})
    else:
        api("POST", f"/repos/{repo}/issues/{numero}/comments", {"body": cuerpo})
    etiquetar(repo, numero, completo)
    if en_lista:
        api("PATCH", f"/repos/{repo}/pulls/{numero}", {"state": "closed"})

    resumen = os.environ.get("GITHUB_STEP_SUMMARY")
    if resumen and resumen_en_log:
        with open(resumen, "a", encoding="utf-8") as f:
            f.write(cuerpo.replace(MARCA, "") + "\n")
    if resumen_en_log:
        print(cuerpo)
    return completo


def etiquetar(repo, numero, completo):
    """Pone la etiqueta ✅ completo o ❌ incompleto y quita la contraria."""
    for nombre, color, desc in ETIQUETAS.values():
        api("POST", f"/repos/{repo}/labels",
            {"name": nombre, "color": color, "description": desc})  # 422 si ya existe
    poner, quitar = ETIQUETAS[completo][0], ETIQUETAS[not completo][0]
    api("POST", f"/repos/{repo}/issues/{numero}/labels", {"labels": [poner]})
    api("DELETE", f"/repos/{repo}/issues/{numero}/labels/{urllib.parse.quote(quitar)}")


def prs_abiertos(repo):
    """Lista (numero, autor) de los Pull Requests abiertos de alumnos.

    Se omiten los de dueños, miembros de la organización y colaboradores."""
    equipo = {"OWNER", "MEMBER", "COLLABORATOR"}
    lista, pagina = [], 1
    while True:
        st, prs = get(f"/repos/{repo}/pulls?state=open&per_page=100&page={pagina}")
        if st != 200 or not prs:
            break
        lista += [(p["number"], p["user"]["login"]) for p in prs
                  if p.get("author_association") not in equipo]
        if len(prs) < 100:
            break
        pagina += 1
    return lista


def usuarios_de_la_lista(ruta):
    usuarios = []
    with open(ruta, encoding="utf-8") as f:
        for linea in f:
            m = re.search(r"github\.com/([A-Za-z0-9-]+)", linea)
            if linea.strip().startswith("|") and m and m.group(1) != "usuario-ejemplo":
                usuarios.append(m.group(1))
    return list(dict.fromkeys(usuarios))


def modo_todos():
    repo = os.environ.get("REPO", "")
    comentar = os.environ.get("COMENTAR", "").lower() == "true"
    extra = [u.strip().lstrip("@") for u in os.environ.get("USUARIOS", "").split(",") if u.strip()]
    abiertos = prs_abiertos(repo) if repo else []
    pr_de = {}
    for numero, autor in abiertos:
        pr_de.setdefault(autor.lower(), []).append(numero)
    usuarios = list(dict.fromkeys(usuarios_de_la_lista(ARCHIVO_LISTA)
                                  + [a for _, a in abiertos] + extra))
    if comentar:
        for numero, autor in abiertos:
            verificar_pr(repo, numero, autor, resumen_en_log=False)
    cols = list(MODULOS)
    lineas = ["# 📊 Avance de los alumnos", "",
              f"Repositorio revisado de cada alumno: `USUARIO/{REPO_PRACTICA}`", "",
              f"Pull Requests abiertos de alumnos: **{len(abiertos)}** · "
              f"alumnos revisados: **{len(usuarios)}**", "",
              "| Alumno | PR | " + " | ".join(cols) + " | Avance | Calificación | Archivos | Periodo |",
              "|---|---|" + "|".join(":-:" for _ in cols) + "|:-:|:-:|:-:|---|"]
    for u in usuarios:
        res, info = revisar(u)
        por_mod = {m: [r[2] for r in res if r[0] == m] for m in cols}
        marcas = [("✅" if por_mod[m] and all(por_mod[m]) else "❌") for m in cols]
        hechos = marcas.count("✅")
        periodo = f"{info['desde']} → {info['hasta']}" if info else "sin repo"
        commits = info["commits"] if info else 0
        prs = " ".join(f"[#{n}](https://github.com/{repo}/pull/{n})"
                       for n in pr_de.get(u.lower(), [])) or "—"
        lineas.append(f"| [@{u}](https://github.com/{u}/{REPO_PRACTICA}) | {prs} | "
                      + " | ".join(marcas) + f" | {hechos}/{len(cols)} | {fmt(calificacion(res))} / {fmt(TOTAL)} | {commits} | {periodo} |")
    if not usuarios:
        lineas.append("| (no hay alumnos registrados todavía) |" + " |" * (len(cols) + 5))
    if comentar:
        lineas += ["", f"Se dejó o actualizó el comentario del robot en {len(abiertos)} Pull Requests."]
    lineas += ["", "Módulos: 02 GET y 404 · 03 perfil en JSON · 04 POST · 05 filtro y headers · "
               "06 autenticación y `.env` · 07 diseño de la API · 08 código"]
    reporte = "\n".join(lineas)
    resumen = os.environ.get("GITHUB_STEP_SUMMARY")
    if resumen:
        with open(resumen, "a", encoding="utf-8") as f:
            f.write(reporte + "\n")
    print(reporte)


MARCA_AVANCE = "<!-- avance-curso -->"
TITULO_AVANCE = "Revisar mi avance"


def modo_avance():
    """Revisa el avance de quien abrió el Issue "Revisar mi avance" y le contesta ahí mismo."""
    repo = os.environ["REPO"]
    numero = os.environ["ISSUE_NUMBER"]
    autor = os.environ["AUTOR"]
    res, info = revisar(autor)
    nota = calificacion(res)
    llenos = round(nota / TOTAL * 10)
    barra = "🟩" * llenos + "⬜" * (10 - llenos)

    partes = [MARCA_AVANCE, f"## 📈 Tu avance en el curso, @{autor}", "",
              f"**Calificación hasta ahora: {fmt(nota)} / {fmt(TOTAL)}**", "", barra, ""]
    pendientes = sorted((r for r in res if not r[2]), key=lambda r: r[0])
    if info is None:  # sin repo: el primer paso es crearlo
        pendientes.sort(key=lambda r: "No existe" not in r[3])
    if not pendientes:
        partes += ["🎉 **¡Tienes todo completo!** Ya puedes hacer el "
                   f"[reto final]({URL_CURSO}/tree/main/reto-final) para aparecer en la lista de alumnos.", ""]
    else:
        mod, desc, _, det, _ = pendientes[0]
        partes += [f"👉 **Tu siguiente paso:** módulo [{mod}]({URL_CURSO}/tree/main/{MODULOS[mod]}) · {desc}"
                   + (f" ({det})" if det else ""), ""]
    if info is None:
        partes += [f"💡 No encontré tu repo `{autor}/{REPO_PRACTICA}`. Créalo **público** en tu cuenta, "
                   "con ese nombre exacto, como dice el curso.", ""]
    partes += [f"### Tu repositorio de práctica: [{autor}/{REPO_PRACTICA}](https://github.com/{autor}/{REPO_PRACTICA})",
               "", tabla_revisiones(res), "",
               "🔁 **Para volver a revisar**, termina tu siguiente ejercicio, haz `git push` y escribe aquí "
               "un comentario que diga `/revisar`.",
               "", "<sub>Este Issue solo revisa tu avance. Para entregar, haz el reto final.</sub>"]
    cuerpo = "\n".join(partes)
    api("POST", f"/repos/{repo}/issues/{numero}/comments", {"body": cuerpo})

    resumen = os.environ.get("GITHUB_STEP_SUMMARY")
    if resumen:
        with open(resumen, "a", encoding="utf-8") as f:
            f.write(cuerpo.replace(MARCA_AVANCE, "") + "\n")
    print(cuerpo)


if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) > 1 else "todos"
    {"pr": modo_pr, "avance": modo_avance}.get(modo, modo_todos)()
