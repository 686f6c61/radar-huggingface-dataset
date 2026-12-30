# rosswaycaster/funcs-v0.1

## Resumen

Funcs v0.1 es un paquete de modelos base, vocabularios y "cartridges" de demostración publicado por el usuario rosswaycaster en Hugging Face, vinculado al proyecto Funcs (funcs.com). Su propósito declarado es extraer campos estructurados y emparejar comandos de aplicación de forma local, ejecutándose en JavaScript y TypeScript (con soporte de WebGPU y WASM), sin depender de una API remota.

El repositorio de Hugging Face corresponde a los pesos base de la versión v0.1, mientras que la model card describe la release v0.2.1 del proyecto. Los modelos incluidos se organizan en cuatro variantes: Light, Standard, Pro (todos con vocabulario "Ettin") e Intent (con vocabulario "MiniLM"). El entrenamiento de tareas concretas se realiza mediante "cartridges" que fijan definiciones de campos o identificadores de comandos, dejando los pesos base sin cambios.

Es relevante para desarrolladores que necesiten extracción de información estructurada y clasificación de intenciones en el cliente (navegador, Node.js o apps móviles) con requisitos de privacidad y latencia propios de la inferencia local. El tamaño del repositorio es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no describe la arquitectura de los modelos base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (la model card enumera también Apache-2.0; la ficha de Hugging Face indica MIT) |
| Formato de pesos | no disponible (el repo incluye modelos, vocabularios y cartridges; se descargan con la CLI `@rosswaycaster/funcs`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de los modelos base (no se indica si son transformers, encoders o modelos específicos de extracción). La model card menciona cuatro modelos base (Light, Standard, Pro e Intent) asociados a dos vocabularios: "Ettin" para Light, Standard y Pro, y "MiniLM" para Intent. Este último nombre sugiere una familia de encoders tipo MiniLM, pero no se confirma en la documentación proporcionada.

El entrenamiento se plantea en dos capas: unos pesos base que no cambian en la versión 0.2.1 y unos "cartridges" entrenados específicamente para un conjunto de definiciones de campos o de identificadores y etiquetas de comandos. Las demos de extracción incluidas cubren esquemas anidados entrenados por separado. La model card recomienda comparar resultados en ejemplos reservados antes de usar un cartridge para decisiones automatizadas. No se proporcionan datos sobre volumen de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Extracción de campos estructurados a partir de texto, con soporte de esquemas anidados entrenados por separado.
- Emparejamiento de comandos de aplicación (clasificación de intención) mediante cartridges de tipo Intent.
- Ejecución local en JavaScript y TypeScript, con soporte de WebGPU y WASM.
- Integración en navegador, Node.js (v24 o superior) y apps iOS y Android.
- Flujo de trabajo de entrenamiento de cartridges mediante el Trainer web o la CLI.
- Verificación de integridad de los modelos descargados (`verify` con SHA-256).
- No se documentan capacidades de generación de texto libre, razonamiento multi-paso, tool calling, visión ni audio.

## Casos de uso

- Extracción de datos de reservas (booking): usar el cartridge `*-booking.func` para convertir texto libre de un usuario en campos estructurados de reserva (fechas, servicio, identificadores) y validarlos antes de enviarlos al backend.
- Procesamiento de facturas: con `*-invoice.func`, extraer campos de facturas o descripciones de gastos en el cliente, evitando enviar documentos a un servicio externo.
- Clasificación de tickets de soporte: con `*-support.func`, asignar categorías y extraer datos relevantes de mensajes de soporte antes de encaminarlos.
- Enrutado de comandos en editores: con `intent-editor.func`, mapear instrucciones del usuario a identificadores de comando del editor sin salir del navegador.
- Asistente de comercio electrónico: con `intent-commerce.func`, detectar intenciones de compra, consulta o cancelación y extraer los campos asociados.
- Procesamiento local en apps móviles: ejecutar extracción de campos en iOS o Android según la guía de tareas móviles, manteniendo los datos en el dispositivo.
- Despliegue en el navegador con WebGPU: ejecutar los modelos directamente en el cliente para reducir latencia y coste de servidor en formularios y asistentes web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño total del repositorio es de 0,1 GB, lo que sugiere modelos pequeños, pero no se detallan tamaños por variante (la model card remite a `models.manifest.json`).
- GPU recomendadas: no disponible. El proyecto está orientado a WebGPU en navegador y a ejecución en Node.js y dispositivos móviles.
- Ejecución en GPU de consumo: no se confirma; el soporte de WebGPU implica ejecución en GPUs integradas en navegadores compatibles, sin especificaciones concretas.
- Opciones de despliegue: paquete `@rosswaycaster/funcs` (Node.js 24+), navegador con WebGPU/WASM, apps iOS y Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Funcs v0.1 (rosswaycaster) | no disponible | no disponible | Extracción de campos y emparejamiento de comandos en local | MIT (y Apache-2.0 en la model card) | Hugging Face y npm (`@rosswaycaster/funcs`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no documenta arquitectura, tamaño de parámetros, contexto ni idiomas soportados; la evaluación técnica detallada requiere consultar `models.manifest.json` y `NOTICES.txt` en el repositorio de GitHub.
- El repositorio de Hugging Face es v0.1 mientras la model card describe v0.2.1; los pesos base se declaran sin cambios en 0.2.1, pero conviene verificar la correspondencia de versiones.
- La licencia aparece como MIT en la ficha de Hugging Face y como MIT más Apache-2.0 en la model card; es necesario confirmar la licencia aplicable a cada componente (modelos, vocabularios, cartridges y código) en `NOTICES.txt`.
- Los cartridges entrenados para tareas concretas deben validarse en ejemplos reservados antes de tomar decisiones automatizadas, según advierte la model card.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Soporte de idiomas restringido o no documentado: no disponible.
- Requiere Node.js 24 o superior para la CLI de descarga y verificación.

## Enlaces

- Hugging Face: https://huggingface.co/rosswaycaster/funcs-v0.1
- Sitio del proyecto: https://funcs.com
- Release v0.2.1: https://github.com/rosswaycaster/funcs/releases/tag/v0.2.1
- Definiciones de campos de las demos: https://github.com/rosswaycaster/funcs/blob/v0.2.1/site/data/demos.mjs
- Manifiesto de modelos: https://github.com/rosswaycaster/funcs/blob/v0.2.1/models.manifest.json
- Avisos de licencias y fuentes upstream: https://github.com/rosswaycaster/funcs/blob/v0.2.1/NOTICES.txt
- Trainer: https://funcs.com/trainer
- Guía de cartridges (CLI): https://funcs.com/docs/cartridges
- Guía de tareas móviles: https://funcs.com/docs/mobile#mobile-tasks
