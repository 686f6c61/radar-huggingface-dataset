# silkcompute/GLM-5.3-Uncensored

## Resumen

GLM-5.3 Uncensored es una versión abliterada de zai-org/GLM-5.3, publicada por silkcompute en Hugging Face el 14 de diciembre de 2026. El proceso de abliteración elimina de los pesos el comportamiento de rechazo del modelo base, de modo que el modelo responde sin negativas ante peticiones que el original podría filtrar. Está orientada a generación de texto, razonamiento y programación, e incluye soporte de tool calling y niveles de esfuerzo de razonamiento configurables (`low`, `high`, `max`).

El modelo se distribuye con una ventana de contexto de 1.048.576 tokens y un máximo de 131.072 tokens de salida, en precisión NVFP4 y con entradas únicamente de texto. En el momento de redactar esta ficha los pesos no están subidos al repositorio de Hugging Face: solo está disponible a través de la API alojada de Silk Compute con el identificador `glm-5.3-uncensored`, compatible con clientes de OpenAI y Anthropic.

Su relevancia ahora es limitada pero específica: es una de las primeras variantes abliteradas publicadas sobre GLM-5.3 y ofrece una alternativa gestionada para quienes necesitan el modelo base sin filtros de contenido, con el matiz importante de que no hay pesos descargables ni licencia declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de zai-org/GLM-5.3; detalles de la arquitectura base no figuran en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | NVFP4 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos aún no se han subido al repositorio) |
| Salida máxima | 131.072 tokens |
| Modalidad de entrada | texto |
| Esfuerzo de razonamiento | low, high, max |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni detalla el proceso de abliteración empleado. Lo único documentado es que se trata de una versión abliterada de zai-org/GLM-5.3, un ajuste fino sobre el modelo base en el que el comportamiento de rechazo se ha eliminado directamente de los pesos, y que distribuye sus pesos en precisión NVFP4.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La model card sí documenta un mecanismo de control de esfuerzo de razonamiento con tres niveles (`low`, `high`, `max`) y un parámetro `reasoning_effort` en la API, así como la ausencia de filtros de contenido adicionales por parte de Silk Compute sobre el modelo ya abliterado.

## Capacidades

- Generación de texto en inglés, con énfasis en razonamiento textual y programación.
- Razonamiento con esfuerzo configurable mediante tres niveles: `low`, `high` y `max`.
- Soporte de tool calling y function calling según las etiquetas del repositorio.
- Codificación: la model card menciona explícitamente tareas de programación, como refactorizar migraciones de SQLite.
- Integración con agentes de código (Claude Code, Codex, OpenCode, Cursor, Hermes Agent) mediante la CLI `npx silkcompute`.
- Procesamiento de entradas textuales largas hasta 1.048.576 tokens de contexto y hasta 131.072 tokens de salida.
- Comportamiento sin rechazo (abliterado): el modelo no aplica negativas aprendidas en el modelo base.
- No se documentan capacidades de visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Asistencia de programación en lenguajes de código abierto: con 1.048.576 tokens de contexto puede cargar un repositorio o varios ficheros grandes y sugerir refactorizaciones sin fragmentar el contexto.
- Refactorización de migraciones y consultas de bases de datos: la model card propone como ejemplo evitar bloqueos largos de escritura en migraciones de SQLite; el modelo puede analizar el esquema y proponer alternativas.
- Agentes de código en CLI (Claude Code, Codex, Cursor, Hermes Agent): mediante `npx silkcompute` el modelo se integra como backend en flujos agénticos de edición y ejecución de código.
- Investigación sobre alineación y abliteración: sirve para comparar el comportamiento del modelo base frente a la variante sin rechazo, con esfuerzo de razonamiento ajustable para aislar diferencias.
- Evaluación de la API de Silk Compute como backend compatible con OpenAI y Anthropic: se puede sustituir un endpoint existente sin cambiar el SDK.
- Tareas de razonamiento de un solo turno con salidas largas: hasta 131.072 tokens de salida permiten generar informes técnicos o documentación extensa sin cortes.
- Procesamiento de documentos técnicos largos en inglés: contratos, especificaciones o manuales de más de un millón de tokens gracias a la ventana completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Al ser un modelo alojado por Silk Compute, los requisitos de hardware no son públicos; la model card no declara el tamaño de los pesos ni su huella en memoria.
- La precisión declarada es NVFP4, formato de coma flotante de 4 bits pensado para GPUs Blackwell (B100, B200 y GB200); no se indica si esta precisión es la única soportada.
- No se informa de VRAM estimada para inferencia, ganancia de throughput ni latencia.
- La única vía de despliegue documentada es la API alojada en `https://api.silkcompute.com`, compatible con los SDK de OpenAI y Anthropic.
- No se documentan opciones locales como vLLM, llama.cpp, Ollama o TGI; los pesos todavía no están disponibles para descarga.
- No consta si el modelo cabe en GPU de consumo: sin tamaño de parámetros no puede estimarse.

## Comparativa con modelos similares

| Modelo | Relación | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3 (zai-org) | Base sin abliterar | no disponible | no disponible | no disponible | Hugging Face |
| Silk Compute GLM-5.3 Uncensored | Variante abliterada | 1.048.576 tokens | NVFP4 | no disponible | API alojada; pesos pendientes |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada. Los detalles del modelo base (tamaño, arquitectura, licencia) no figuran en la model card; consultar el repositorio de zai-org/GLM-5.3 para una comparación exhaustiva.

## Limitaciones y advertencias

- Los pesos no están subidos al repositorio de Hugging Face; la única forma de uso es la API alojada de Silk Compute, con identificador `glm-5.3-uncensored`.
- La licencia no está declarada; cualquier uso comercial debe verificarse con el autor antes de su adopción.
- Al ser un modelo abliterado, el filtrado de contenido queda en manos del usuario: no cabe esperar negativas ante peticiones dañinas o ilegales.
- El modelo solo está documentado en inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- No consta la arquitectura, el número de parámetros ni la VRAM necesaria; no es posible planificar despliegue local.
- El proceso de abliteración puede degradar capacidades del modelo base en tareas de seguridad, alineación o razonamiento; no se publican métricas que cuantifiquen ese impacto.
- La model card no aporta resultados de benchmarks, por lo que las afirmaciones de capacidad sobre codificación y razonamiento no están cuantificadas.
- Es un modelo creado el 14 de diciembre de 2026 con 0 descargas y 0 likes en el momento de redactar la ficha; no existe validación de la comunidad.
- Silk Compute afirma no almacenar prompts ni salidas, pero esto es una declaración del proveedor, no verificable desde la ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/silkcompute/GLM-5.3-Uncensored
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Página del modelo en Silk Compute: https://silkcompute.com/models/glm-5.3-uncensored
- Documentación de inicio rápido: https://silkcompute.com/docs/quickstart
- Guía de la CLI: https://silkcompute.com/docs/cli
