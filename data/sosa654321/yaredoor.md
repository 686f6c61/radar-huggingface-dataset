# Sosa654321/yaredoor

## Resumen

YareDoor (یارِ دور) es un repositorio publicado en Hugging Face por el usuario Sosa654321 que no contiene un modelo de lenguajes entrenado, sino el espejo de código de una plataforma de automatización para un servicio de conserjería y encargos personales ("personal errand & concierge service") operado en Irán para clientes residentes en el extranjero. La plataforma es bilingüe (persa con escritura de derecha a izquierda e inglés) y está construida sobre un único Cloudflare Worker con bases de datos D1, KV y R2, una cadena de proveedores de IA multicapa y un bot de Telegram.

El problema que aborda es la coordinación de encargos y compras dentro de Irán para clientes que viven fuera del país, con una restricción de diseño explícita de coste cero (0 USD al mes) sobre planes gratuitos de Cloudflare, GitHub y Telegram. El repositorio tiene un tamaño de 0,0 GB y no incluye pesos de modelo, ficheros safetensors ni artefactos de cuantización; las etiquetas incluyen `concierge`, `cloudflare-workers`, `telegram-bot`, `persian`, `iran` y `zero-cost`.

Su relevancia radica en la arquitectura de orquestación que documenta: una cadena de proveedores de IA con degradación controlada (`Workers AI`, Hugging Face, GitHub Models, caché en KV y plantilla de reserva sin claves) y un registro de habilidades (skills) con control de cuotas y trazabilidad de pedidos. Para investigadores y desarrolladores interesados en sistemas de agentes de bajo coste puede resultar útil como referencia de diseño, pero no debe evaluarse como un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplicable: espejo de código de una aplicación (Cloudflare Worker + D1 + KV + R2), no un modelo de IA |
| Parametros totales | no disponible (el repositorio no contiene pesos de modelo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (depende del proveedor de IA en la cadena: Workers AI, Hugging Face o GitHub Models) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | Persa (fa) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (no hay pesos; el repositorio contiene código, SQL, configuración de `wrangler` y una aplicación React 19) |

## Arquitectura y entrenamiento

No existe entrenamiento de modelo: el repositorio es un espejo de código fuente, según la propia model card ("Uploaded to Hugging Face as a code mirror"). El sistema descrito se compone de un único Cloudflare Worker con tres puntos de entrada: una tarea programada con `cron` cada 5 minutos que consume una cola de tareas en D1 con bloqueo optimista y un máximo de 3 reintentos; webhooks HTTP (Telegram como vía principal y WhatsApp tras la bandera `WHATSAPP_ENABLED=false`); y una API de administración protegida con `ADMIN_TOKEN`.

La inferencia se delega a una cadena de proveedores con conmutación por error: `Workers AI → Hugging Face → GitHub Models → caché en KV → plantilla de reserva`, de modo que, en ausencia de claves, el sistema sigue produciendo respuestas mediante plantillas ("zero-key resilience"). El raspado web usa `fetch` simple y solo recurre a Steel Browser para páginas con JavaScript, con límite de coste. La publicación de contenido sigue la secuencia `Zernio → Instagram Graph → cola de aprobación manual en Telegram`, con `PUBLISH_DRY_RUN=1` por defecto.

El diseño incluye salvaguardas explícitas: los precios provienen únicamente de la tabla `settings`, los temas sensibles (medicamentos, familia) se derivan directamente a un operador humano, todas las transiciones se registran en `order_events` y se elimina la información personal identificable de los registros. El paquete de habilidades incluye `answer_question`, `create_order`, `notify_operator`, `check_and_report` y `publish_post`.

## Capacidades

- Orquestación de agentes con enrutado entre varios proveedores de IA y degradación a plantillas sin necesidad de claves.
- Gestión de pedidos: alta, eventos de estado y seguimiento mediante códigos con el prefijo `YD-`.
- Atención conversacional bilingüe persa (RTL) e inglés (LTR) a través de bot de Telegram.
- Consulta de precios anclada a la tabla `settings` y estimación de precios en la interfaz web.
- Enrutado de temas sensibles a un operador humano.
- Automatización de publicación en redes con modo de simulación (`PUBLISH_DRY_RUN`) y aprobación manual previa.
- Cola de tareas persistente con bloqueo optimista y reintentos limitados.
- Control de cuotas y contabilidad de uso mediante la tabla `usage_ledger` y el paquete `quota`.
- Mapa de cobertura de ciudades de Irán en la interfaz (React 19, Tailwind 4, Leaflet).

## Casos de uso

- Gestión de encargos para clientes en el extranjero: un cliente fuera de Irán solicita una compra o gestión dentro del país; el bot de Telegram recibe la petición, la habilidad `create_order` genera un pedido en D1 con código `YD-…` y `check_and_report` notifica los cambios de estado. Es adecuado porque todo el flujo queda registrado en `order_events`.
- Atención al cliente bilingüe en Telegram: la cadena de proveedores de IA responde en persa o inglés según el idioma del usuario y, si no hay claves disponibles, la plantilla de reserva mantiene una respuesta válida en lugar de fallar.
- Derivación de casos sensibles a operadores humanos: consultas sobre medicamentos o asuntos familiares se enrutan directamente a un operador, lo que reduce el riesgo de respuestas inapropiadas en un servicio de conserjería.
- Automatización de publicación en redes sociales: el paquete `publish` combina Zernio, Instagram Graph y una cola de aprobación manual en Telegram; con `PUBLISH_DRY_RUN=1` se puede validar el flujo completo sin publicar nada.
- Estimación de precios y consulta de cobertura: la interfaz web calcula precios desde la tabla `settings` y muestra un mapa de ciudades iraníes con Leaflet para verificar la cobertura antes de aceptar el pedido.
- Ejecución programada de tareas de comprobación: el `cron` cada 5 minutos consume la cola de D1 con bloqueo optimista y hasta 3 intentos, útil para reintentar notificaciones o comprobaciones de estado sin intervención manual.
- Referencia de arquitectura para agentes de coste cero: el repositorio documenta en `COSTS.md` y `ARCHITECTURE.md` cómo mantener una restricción estricta de 0 USD al mes sobre planes gratuitos, como plantilla para proyectos con presupuesto nulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no distribuye un modelo propio ni incluye evaluaciones de calidad, latencia o throughput.

## Requisitos de hardware

- No requiere GPU para el modelo: el repositorio no contiene pesos y la inferencia se delega a servicios gestionados (Cloudflare Workers AI, Hugging Face Inference, GitHub Models).
- El runtime de producción es Cloudflare Workers, por lo que la ejecución se realiza en el borde de la red sin máquinas propias; el almacenamiento usa D1 (SQL), KV y R2.
- Para el desarrollo local y el despliegue se necesita Node.js y Wrangler (`npm install`, `npx wrangler d1 create`, `npx wrangler kv namespace create`, `npx wrangler deploy`).
- Opciones de despliegue documentadas: Cloudflare Workers como destino principal; la aplicación de interfaz (React 19, Tailwind 4, Leaflet) se empaqueta con Vite.
- El raspado de páginas con JavaScript depende de Steel Browser, sin requisitos de hardware locales especificados.
- Latencia y throughput: no disponibles; dependen del proveedor de IA que atienda cada petición y de los límites de los planes gratuitos.

## Comparativa con modelos similares

No hay modelos comparables en sentido estricto, porque YareDoor no es un modelo de lenguajes sino una aplicación de orquestación. A modo de referencia de categoría (plataformas de agentes con despliegue en el borde y proveedores gestionados):

| Proyecto | Naturaleza | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YareDoor (este repositorio) | Aplicación de conserjería sobre Cloudflare Workers | No aplica | Depende del proveedor | MIT | Repositorio público en Hugging Face; código fuente en un repositorio privado de GitHub |
| Un modelo pequeño abierto tipo Qwen2.5-7B-Instruct | Modelo de lenguajes | 7,6 B | 32 768 tokens (según su model card) | Apache 2.0 | Pesos públicos |
| Un modelo de referencia como Llama 3.1 8B Instruct | Modelo de lenguajes | 8 B | 128 000 tokens (según su model card) | Licencia comunitaria de Llama | Pesos públicos con registro |

Los datos de las dos filas de modelos de lenguajes son referencias generales de la categoría y no han podido contrastarse con la información proporcionada sobre este repositorio; para YareDoor, la comparación solo es válida en términos de licencia (MIT, permisiva) y de restricción de coste (0 USD al mes sobre planes gratuitos).

## Limitaciones y advertencias

- No es un modelo: quien busque pesos, safetensors o ficheros GGUF no los encontrará; el tamaño del repositorio es de 0,0 GB.
- El bot de Telegram está creado pero el webhook no está configurado, por lo que no responde a mensajes en el estado actual.
- El nombre de marca es temporal: las rutas y direcciones (`haniye-agent/`, dominios `haniye`) arrastran la marca anterior y no se han renombrado.
- El código fuente de referencia está en un repositorio privado de GitHub (`github.com/Websites-by-AI/Yaredoor`), por lo que el espejo puede quedar desincronizado.
- Las integraciones de pago o publicación dependen de servicios de terceros (Zernio, Instagram Graph, Steel Browser) y de sus límites de plan gratuito; el modo de publicación está en simulación por defecto.
- La cadena de proveedores de IA puede degradar a plantillas, lo que reduce la calidad de las respuestas a texto fijo cuando no hay claves o cuotas agotadas.
- El alcance lingüístico se limita a persa e inglés; no hay datos de otros idiomas.
- Riesgo de alucinación en las respuestas generadas por el proveedor de IA activo; el diseño mitiga parcialmente este riesgo anclando precios a la tabla `settings` y derivando temas sensibles a operadores.
- La licencia MIT permite uso comercial y modificación, pero el proyecto depende de los términos de servicio de Cloudflare, Telegram y los proveedores de IA.
- No se han publicado métricas de calidad, latencia ni evaluaciones; cualquier afirmación de rendimiento sería especulativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sosa654321/yaredoor
- Sitio principal desplegado: https://yaredoor-site.aykanet34.workers.dev/
- Bot de Telegram: https://t.me/YareDoor_bot
- Versión antigua (AI Studio, marcada como legacy): https://haniye-central-agent.ai.studio/
- Landing archivada (Emergent): https://haniye-central--8t6afzvp.preview.emergentagent.com/
- Código fuente de referencia (privado): https://github.com/Websites-by-AI/Yaredoor
- Documentación interna del proyecto: `haniye-agent/ARCHITECTURE.md` y `haniye-agent/COSTS.md` dentro del repositorio
