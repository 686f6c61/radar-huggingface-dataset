# Sosa654321/yaredoor

## Resumen

YareDoor (también denominado Haniye Central Agent) no es un modelo de lenguaje en sentido estricto: es un repositorio publicado en Hugging Face como espejo de código de una plataforma de automatización para un servicio de mandados y conserjería personal operado en Irán para clientes en el extranjero. Lo desarrolla el usuario Sosa654321 y su origen es un repositorio de GitHub privado (`github.com/Websites-by-AI/Yaredoor`).

La plataforma está diseñada bajo la restricción de coste cero (solo niveles gratuitos de Cloudflare, GitHub y Telegram) y se articula alrededor de un único Cloudflare Worker con tres puntos de entrada: un cron cada 5 minutos sobre una cola de tareas en D1, webhooks HTTP (Telegram y, tras una bandera, WhatsApp) y una API de administración protegida con `ADMIN_TOKEN`. El texto generativo no procede de pesos propios, sino de una cadena de proveedores de IA (`Workers AI → Hugging Face → GitHub Models → caché en KV → plantilla de reserva`), de modo que el sistema sigue respondiendo con una plantilla válida incluso sin claves configuradas.

Su relevancia es documental y arquitectónica: sirve como ejemplo de orquestación multi-proveedor de IA con herramientas, identificadores de skills y salvaguardas de coste en un entorno serverless, con interfaz bilingüe persa (RTL) e inglés (LTR). El tamaño del repositorio es 0.0 GB y no contiene pesos ni artefactos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: plataforma de orquestación sobre Cloudflare Workers (un único Worker con cron, HTTP y Admin API) con cadena de proveedores de IA externos; no hay red neuronal propia en el repositorio |
| Parametros totales | no disponible (el repositorio no incluye pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende de cada proveedor de la cadena: Workers AI, Hugging Face o GitHub Models) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Persa (fa, RTL) e inglés (en, LTR) |
| Licencia | MIT |
| Formato de pesos | no aplica; el repositorio contiene código (TypeScript, SQL, TOML) y no safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio describe un Worker único de Cloudflare con tres puntos de entrada: un cron que se ejecuta cada 5 minutos y procesa la cola de tareas en D1 con bloqueo optimista y un máximo de 3 reintentos; webhooks HTTP para el bot de Telegram (principal) y WhatsApp (desactivado con `WHATSAPP_ENABLED=false`); y una Admin API autenticada mediante `ADMIN_TOKEN`. Los bindings de `wrangler.toml` incluyen D1, KV, R2 y Workers AI, y el esquema de base de datos (`db/schema.sql`) contempla tablas como `customers`, `orders`, `order_events`, `tasks`, `settings` y `usage_ledger`.

La cadena de proveedores de IA se resuelve en cascada: Workers AI, después Hugging Face, después GitHub Models, después la caché en KV y, como último recurso, una plantilla de respuesta. Existe un registro de skills empaquetado (`answer_question`, `create_order`, `notify_operator`, `check_and_report`, `publish_post`) y una capa de navegación que primero intenta `fetch` simple y, solo para páginas con JavaScript, recurre a Steel Browser en una ruta lenta y acotada. La publicación sigue el orden `Zernio → Instagram Graph → cola de aprobación manual por Telegram`, con `PUBLISH_DRY_RUN=1` por defecto. Las salvaguardas incluyen precios tomados exclusivamente de la tabla `settings`, derivación directa a un operador humano en asuntos sensibles (medicación, familia), registro completo de eventos en `order_events` y eliminación de datos personales en los registros. No hay datos de entrenamiento ni de ajuste (RLHF/DPO) porque no se entrena ningún modelo.

## Capacidades

- Gestión de conversaciones bilingües persa (RTL) e inglés (LTR) para un servicio de conserjería y mandados.
- Orquestación de tareas en cola sobre D1 con bloqueo optimista y hasta 3 reintentos por tarea, disparada por cron cada 5 minutos.
- Registro de skills invocables: responder preguntas, crear pedidos, notificar al operador, comprobar y reportar, y publicar contenido.
- Cadena de proveedores de IA con degradación gradual y respuesta garantizada mediante plantilla (resiliencia sin claves).
- Enrutado de webhooks para Telegram (activo) y WhatsApp (tras bandera de configuración).
- Navegación web en dos niveles: `fetch` simple y Steel Browser acotado para páginas renderizadas con JavaScript.
- Publicación en redes con flujo de aprobación manual y modo de simulación por defecto.
- Control de acceso a la administración mediante `ADMIN_TOKEN` y API administrativa.
- Salvaguardas de contenido sensible con derivación a operador humano y gestión de presupuesto mediante `usage_ledger`.
- No dispone de modelo de visión, audio ni thinking mode propios: esas capacidades dependerían exclusivamente del proveedor seleccionado en la cadena.

## Casos de uso

- Atención al cliente de un servicio de mandados en Irán para clientes en el extranjero: el bot de Telegram recibe las solicitudes, las normaliza en una de las dos lenguas y las persiste en la tabla `orders`, mientras el cron de 5 minutos procesa la cola de tareas sin intervención humana.
- Gestión y seguimiento de pedidos: cada cambio de estado se registra en `order_events`, de modo que el cliente puede consultar el historial y el operador dispone de trazabilidad completa.
- Derivación de casos sensibles a un humano: las consultas sobre medicación o asuntos familiares se enrutan directamente al operador mediante la skill `notify_operator`, evitando respuestas automáticas en dominios de riesgo.
- Automatización de publicaciones en redes sociales: el flujo `publish_post` envía el contenido a una cola de aprobación por Telegram con `PUBLISH_DRY_RUN=1`, lo que permite revisar antes de publicar en Instagram Graph.
- Operación con presupuesto cero: la cadena Workers AI → Hugging Face → GitHub Models → KV → plantilla evita costes de API y mantiene una respuesta válida aunque todas las claves falten o fallen.
- Monitorización y reporte periódico: la skill `check_and_report` se ejecuta desde el cron para verificar el estado del sistema y emitir informes sin coste adicional.
- Administración y auditoría: la Admin API con `ADMIN_TOKEN` permite consultar pedidos, ajustar precios en la tabla `settings` y revisar el `usage_ledger` para vigilar el consumo de cada proveedor.
- Demostración de arquitectura serverless multi-proveedor: el subdirectorio `src/` (React 19, Tailwind 4, Leaflet) incluye una vista de exploración de arquitectura y un mapa de cobertura de Irán, útil como material de referencia técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere GPU: toda la inferencia se delega a proveedores externos (Workers AI, Hugging Face, GitHub Models) y el cálculo propio se ejecuta en el entorno de ejecución de Cloudflare Workers.
- VRAM estimada: no aplica. El repositorio no incluye pesos que cargar en memoria.
- GPU recomendadas: no aplica; la plataforma está pensada para ejecutarse sin servidor propio.
- Cabe en GPU de consumo: no procede, al no existir inferencia local en el repositorio.
- Opciones de despliegue: `npx wrangler deploy` sobre Cloudflare Workers, con D1, KV, R2 y Workers AI configurados en `wrangler.toml`; navegador opcional Steel Browser para páginas JavaScript.
- Latencia y throughput estimados: no disponible; dependen del proveedor que resuelva cada petición y del tiempo de ejecución del cron (cada 5 minutos).

## Comparativa con modelos similares

| Aspecto | YareDoor (Haniye Central Agent) | Modelo de lenguaje open source (p. ej. Qwen / Llama de 7-8B) | Framework de agentes serverless |
|---|---|---|---|
| Naturaleza | Espejo de código de una plataforma de orquestación | Pesos y tarjeta de modelo | Código de orquestación |
| Parametros | No aplica (sin pesos) | Miles de millones, según variante | No aplica |
| Contexto | Depende del proveedor en la cadena | 8K-128K según modelo | Depende del LLM conectado |
| Rendimiento | No hay benchmarks publicados | MMLU, HumanEval, etc. publicados | No aplica |
| Licencia | MIT | MIT, Apache-2.0 o licencias propias | MIT/Apache-2.0 |
| Disponibilidad | Repositorio de 0.0 GB, 0 descargas, 0 likes | Amplia disponibilidad en Hugging Face | Variable |

No se dispone de datos comparativos de rendimiento para el repositorio, por lo que la tabla anterior es estructural y no cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado: no puede cargarse con `transformers`, `llama.cpp` ni Ollama, y la petición de inferencia no tiene sentido sin configurar primero uno de los proveedores de IA externos.
- El proyecto está etiquetado como "Phase 0" y "skeleton"; el propio creador indica que el webhook de Telegram está creado pero aún no configurado.
- El origen es un repositorio de GitHub privado (`github.com/Websites-by-AI/Yaredoor`), por lo que no existe historial público de revisión, issues ni auditoría de terceros.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 2026-12-24: no hay evidencia de uso real ni de validación por parte de la comunidad.
- La licencia MIT permite uso comercial, pero las dependencias de terceros (proveedores de IA, Telegram, Cloudflare, Instagram Graph) imponen sus propias condiciones que deben verificarse por separado.
- La restricción de coste cero depende de los límites de nivel gratuito de Cloudflare, GitHub y Telegram: superar esos límites rompe la premisa de `$0/month` y puede degradar la cadena a la plantilla de reserva.
- No hay datos medidos de sesgos, alucinación o calidad de traducción persa-inglés; estos riesgos recaen íntegramente en el proveedor seleccionado en cada petición.
- Las salvaguardas (precios solo desde `settings`, derivación de temas sensibles, eliminación de PII en registros) dependen de la configuración correcta; un despliegue mal configurado, por ejemplo con `PUBLISH_DRY_RUN=0`, puede publicar contenido no aprobado.
- Al tratarse de un servicio que maneja pedidos y datos de clientes, el despliegue real exige gestionar secretos correctamente (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_WEBHOOK_SECRET`, `ADMIN_TOKEN`) y no reutilizar los valores de `.env.example`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sosa654321/yaredoor
- Tienda y panel de administración en AI Studio: https://haniye-central-agent.ai.studio/
- Vista previa estática (Emergent): https://haniye-central--8t6afzvp.preview.emergentagent.com/
- Bot de Telegram: https://t.me/YareDoor_bot
- Repositorio de origen (privado): github.com/Websites-by-AI/Yaredoor
