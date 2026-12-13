# tomronixcoder/dk-hark-pro

## Resumen

DK HARK PRO (Phase 1) es un repositorio publicado en Hugging Face bajo el identificador `tomronixcoder/dk-hark-pro` que, segun su model card, contiene el codigo fuente de una aplicacion web autocontenida para construir software asistido por IA. No se trata de un modelo de lenguaje con pesos entrenados, sino de un "AI software builder": una plataforma donde el usuario describe una aplicacion y un agente la planifica, escribe los ficheros, ejecuta comandos en un sandbox, previsualiza el resultado y lo despliega.

La aplicacion esta construida sobre Next.js 14 (App Router), Prisma y PostgreSQL, e integra claves de proveedores de IA cifradas en reposo con AES-256-GCM. El bucle del agente (planificar, escribir, ejecutar comando, finalizar) se transmite mediante Server-Sent Events (SSE), e incluye editor de codigo, previsualizacion, snapshots, despliegues a Vercel, Netlify, GitHub, Cloudflare o zip estatico, cola de aprobacion con politica de bloqueo duro, notificaciones y pagina de integraciones.

El repositorio no expone parametros, arquitectura de red neuronal, contexto ni licencia, y cuenta con 0 descargas y 0 likes en el momento de la consulta. Su relevancia es la de una plantilla de despliegue y orquestacion de agentes de codigo, no la de un modelo base evaluable con benchmarks de razonamiento o generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es una aplicacion web Next.js 14 App Router + Prisma + PostgreSQL con bucle de agente sobre proveedores externos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del proveedor de IA configurado por el usuario) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene codigo fuente, Dockerfile, Dockerfile.hf, scripts y migraciones Prisma; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay entrenamiento de modelo en el sentido habitual. El repositorio describe una aplicacion con dos imagenes Docker: `Dockerfile` (autoalojada, puerto 3000, incluye CLI de Docker para sandboxes por proyecto) y `Dockerfile.hf` (Hugging Face Space, puerto 7860, uid 1000 no root, `PORT=7860`, `SANDBOX_PROVIDER=auto`, `ALLOW_PROCESS_FALLBACK=true`, `COOKIE_SECURE=true`). El arranque ejecuta `prisma migrate deploy` y despues `next start`.

El agente opera en cuatro fases encadenadas (plan, write, command, finish) y su salida se emite por SSE. En Hugging Face Spaces no hay Docker-in-Docker, por lo que los comandos se ejecutan como procesos hijos o, si se configura `E2B_API_KEY`, en sandboxes en la nube de E2B. En Docker Compose se monta el socket de Docker para aislar cada proyecto en su propio contenedor. Las claves de proveedores de IA se cifran en reposo con AES-256-GCM y la sesion se firma con `SESSION_SECRET`. Las migraciones Prisma incluyen `init` (todas las tablas) y una migracion opcional `pgvector`.

## Capacidades

- Generacion de aplicaciones web completas a partir de una descripcion en lenguaje natural, mediante un bucle de agente con planificacion, escritura de ficheros y ejecucion de comandos.
- Ejecucion de comandos en sandbox: contenedor Docker por proyecto en autoalojamiento, procesos hijos o E2B en Hugging Face Spaces.
- Previsualizacion integrada del proyecto generado y snapshots del estado del codigo.
- Despliegue a Vercel, Netlify, GitHub, Cloudflare o exportacion a zip estatico.
- Cola de aprobacion y politica de bloqueo duro para comandos o acciones sensibles.
- Autenticacion email/contrasena con rol de administrador (`ADMIN_EMAILS`).
- Gestion de claves de proveedores de IA cifradas en reposo (AES-256-GCM).
- Notificaciones y pagina de integraciones.
- No incluye capacidades propias de vision, audio ni tool calling nativo: depende del proveedor de IA externo que se configure.

## Casos de uso

- Prototipado rapido de aplicaciones web: el usuario describe la app y el agente genera los ficheros, ejecuta comandos y ofrece previsualizacion, lo que reduce el tiempo hasta un primer desplegable.
- Despliegue en infraestructura gratuita: con `Dockerfile.hf` y una base Postgres gestionada (Supabase o Neon) se puede levantar la plataforma en un Hugging Face Space sin coste y sin tarjeta.
- Autoalojamiento con aislamiento por proyecto: `docker compose up -d --build` monta el socket de Docker y asigna un contenedor sandbox a cada proyecto, util para equipos que necesitan separacion de entornos.
- Generacion de sitios estaticos y despliegue en CDN: la exportacion a zip estatico y la integracion con Cloudflare permiten publicar resultados sin servidor.
- Integracion en flujos con aprobacion humana: la cola de aprobacion y la politica de bloqueo duro encajan en entornos donde los comandos ejecutados deben revisarse antes de aplicarse.
- Base para construir herramientas internas de agentes: el bucle SSE, el editor y los snapshots sirven como esqueleto para productos verticales de generacion de codigo.
- Evaluacion de proveedores de IA: al permitir configurar claves de OpenAI, Gemini u otros, se puede comparar el comportamiento del agente con distintos backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM de inferencia: el repositorio no contiene pesos de modelo. El consumo de GPU depende del proveedor de IA externo que se configure.
- Hugging Face Space gratuito: CPU basica, disco efimero, la instancia se suspende por inactividad. Los ficheros de proyecto se persisten en Postgres con `PERSIST_FILES_TO_DB=true`.
- Autoalojamiento: se necesita un host con Docker y Docker Compose, un PostgreSQL accesible y recursos suficientes para ejecutar los contenedores sandbox de cada proyecto.
- Variables obligatorias en ambos entornos: `DATABASE_URL`, `DIRECT_URL` (con fallback a `DATABASE_URL`), `SESSION_SECRET`, `ENCRYPTION_KEY`, `APP_URL`, `COOKIE_SECURE`.
- Opcionales relevantes: `E2B_API_KEY` para sandboxes en la nube, `OPENAI_API_KEY` o `GEMINI_API_KEY` como secretos del Space.
- Latencia y throughput: no disponibles; dependen del proveedor de IA y del hardware del host.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (plataformas de agentes de codigo autoalojables) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio no es un modelo de lenguaje: no se puede evaluar con MMLU, HumanEval ni GSM8K, y no ofrece pesos, tokenizador ni configuracion de inferencia.
- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido; conviene contactar con el autor antes de reutilizarlo en produccion.
- No se declaran idiomas soportados; la interfaz y la documentacion estan en ingles.
- En Hugging Face Spaces no hay Docker-in-Docker: los comandos del agente se ejecutan como procesos hijos, lo que reduce el aislamiento respecto al modo Compose.
- Los Spaces gratuitos se suspenden por inactividad y su disco es efimero; la persistencia depende de Postgres.
- Cambiar `ENCRYPTION_KEY` deja ilegibles las claves de proveedores ya guardadas.
- El propio model card advierte que los modulos marcados como "Coming soon" en la barra lateral no forman parte de la Phase 1.
- Riesgo de ejecucion de comandos arbitrarios si no se configura correctamente la cola de aprobacion y la politica de bloqueo duro.
- Con 0 descargas y 0 likes, no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tomronixcoder/dk-hark-pro
- Documentacion de Spaces Docker: https://huggingface.co/docs/hub/spaces-sdks-docker
- Supabase (base de datos Postgres): https://supabase.com
- Neon (base de datos Postgres): https://neon.tech
- E2B (sandboxes en la nube): https://e2b.dev
- Next.js 14 App Router: https://nextjs.org/docs
- Prisma: https://www.prisma.io/docs
