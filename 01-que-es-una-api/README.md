<img src="../img/01.svg" width="90" align="right" alt="">

# 01 · ¿Qué es una API?

**Objetivo:** entender qué es una API, para qué sirve y dónde la usas todos los días.

## La idea con un restaurante

- **Tú** eres el **cliente**: quieres algo.
- **La cocina** es el **servidor**: tiene lo que quieres.
- **El mesero** es la **API**: lleva tu pedido a la cocina y te trae la respuesta.

No entras a la cocina ni sabes cómo preparan la comida. Solo pides lo que está
en el **menú**, de la forma en que el menú dice. Una **API** (*Application
Programming Interface*, interfaz de programación de aplicaciones) es ese menú:
las reglas para pedirle cosas a otro programa.

```mermaid
sequenceDiagram
    participant C as 💻 Cliente
    participant A as 🧑‍🍳 API
    participant S as 🗄️ Servidor
    C->>A: Petición
    A->>S: Busca los datos
    S-->>A: Datos
    A-->>C: Respuesta
```

## Las usas todos los días

| Cuando tú... | La app le pide a una API... |
|---|---|
| Abres la app del clima | El pronóstico de tu ciudad |
| Das clic en **Iniciar sesión con Google** | Confirmar quién eres |
| Pagas en una tienda en línea | Cobrar con tu tarjeta |
| Ves un mapa dentro de otra app | El mapa y la ruta |
| Revisas tu saldo en la app del banco | Tus movimientos |

Una app casi nunca hace todo sola: junta los servicios de varias APIs.

## ¿Por qué existen?

- **Reutilizar:** nadie programa su propio sistema de mapas; usan una API de mapas.
- **Separar:** la app del celular y la página web usan la misma API, así los datos son iguales en las dos.
- **Proteger:** la API decide qué datos puede ver cada quien. Nadie entra directo a la base de datos.

## Tipos de APIs

| Tipo | Cómo es | ¿Lo vemos? |
|---|---|:-:|
| **REST** | La más común. Usa HTTP, direcciones (URL) y JSON | ✅ Todo el curso |
| **GraphQL** | Una sola dirección; tú escribes exactamente qué datos quieres | Solo mención |
| **SOAP** | Más antigua, usa XML. Se ve en bancos y gobierno | Solo mención |
| **WebSocket** | Conexión abierta en tiempo real (chats, juegos) | Solo mención |

## Públicas y privadas

| | Pública | Privada |
|---|---|---|
| ¿Quién la usa? | Cualquier persona, a veces con registro | Solo la empresa y sus apps |
| Ejemplos | Clima, mapas, JSONPlaceholder | La API interna de un banco |
| ¿Pide llave? | A veces (módulo 06) | Casi siempre |

## ✏️ Ejercicio

1. Abre en tu navegador: <https://jsonplaceholder.typicode.com/users/1>.
   Lo que ves es la **respuesta de una API**. ¿Qué datos trae?
2. Elige 3 apps que uses diario y escribe qué le piden a una API, como en la tabla de arriba.
3. Explícale a un compañero qué es una API usando la comparación del restaurante.

Este módulo es teórico: no deja archivo para el robot y se evalúa en clase.

## ✅ Antes de continuar

- [ ] Puedo explicar qué es una API con mis palabras
- [ ] Sé dar ejemplos de APIs que uso todos los días
- [ ] Sé que REST es el tipo más común

---

[🏠 Inicio](../README.md) · [Siguiente: 02 · HTTP ➡️](../02-http/)
