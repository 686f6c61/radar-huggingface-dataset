# py-model/clef-2-GGUF

## Resumen

Clef 2 GGUF es la conversión a formato GGUF de Cloudflare/clef-2, un modelo de decisión multimodal (image-text-to-text) desarrollado originalmente por Cloudflare y empaquetado por py-model para su ejecución local con llama.cpp y la aplicación Verdict en Apple Silicon. A diferencia de un modelo generativo al uso, Clef 2 no produce respuestas conversacionales: recibe texto, JSON o imágenes junto con un conjunto de preguntas y devuelve, en una sola pasada, la probabilidad de cada respuesta permitida mediante una cabeza de decisión conjunta (joint decision head).

El modelo se apoya en un backbone Qwen4-35B-A3B (arquitectura MoE) y suma una cabeza de decisión en BF16 y un proyector visual también en BF16. Con 55.627.241.604 parámetros totales en los metadatos del Hub, la conversión Q4_K_M ocupa 33,08 GB y requiere al menos 36 GB de memoria unificada en Mac Apple Silicon (48 GB recomendados). La relevancia actual radica en que ofrece una alternativa local y cuantizada para tareas de clasificación y scoring probabilístico estructurado (por ejemplo, estimar la probabilidad de que una reseña describa un defecto), sin necesidad de enviar datos a la nube.

La licencia es Apache 2.0 y el repo acumula 6416 descargas. Existe además una versión experimental IQ1_M orientada a Mac de 16 GB, solo para texto y JSON, no verificada en ese hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen4-35B-A3B (MoE) con cabeza de decisión conjunta y proyector visual separado |
| Parametros totales | 55.627.241.604 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuración de ejemplo del servidor usa un límite de 2.048 tokens por slot; el contexto máximo del modelo no se indica) |
| Tipos de cuantizacion | Q4_K_M (expertos), IQ4_NL (embeddings de token por capa), BF16 (cabeza de decisión y proyector visual); IQ1_M experimental solo texto/JSON |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 56,0 GB |
| Archivos principales | `clef-2-Q4_K_M.gguf` (33,08 GB) y `mmproj-clef-2-BF16.gguf` (0,90 GB) |
| Modelo base | Cloudflare/clef-2 (commit 0fe0dd3) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La conversión parte de Cloudflare/clef-2, cuyo backbone es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). Sobre ese backbone, Clef 2 incorpora una cabeza de decisión conjunta que puntúa simultáneamente todas las preguntas y respuestas permitidas en una única pasada, en lugar de generar texto token a token. El modelo se acompaña de un proyector visual independiente en BF16 (`mmproj-clef-2-BF16.gguf`) que habilita la entrada de imágenes.

La cuantización realizada por py-model usa Q4_K_M para los pesos de los expertos e IQ4_NL para los embeddings de token por capa, manteniendo en BF16 tanto la cabeza de decisión como el proyector visual para preservar la precisión de las probabilidades. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card indica que la conversión se generó con el conversor parcheado de Verdict y que el servidor requiere los parches de Clef 2 de Verdict, ya que las builds estándar de llama.cpp pueden carecer de soporte.

## Capacidades

- Clasificación y scoring probabilístico: devuelve la probabilidad de cada respuesta permitida a un conjunto de preguntas en una sola pasada.
- Entrada multimodal: acepta texto, JSON e imágenes (hasta 32 imágenes por petición si caben en el contexto configurado; el selector de la app admite hasta cuatro).
- Decisiones conjuntas: todas las preguntas se puntúan de forma conjunta; no se debe especificar `mode`.
- Integración con agentes mediante MCP (el build de Verdict incluye la opción "Connect an Agent").
- API de decisiones (`/v1/decisions`) con respuestas estructuradas tipo `answers.<pregunta>.noul`.
- No genera chat completions: el modelo produce probabilidades, no texto libre.
- Soporte de texto y JSON en la variante IQ1_M experimental (sin visión).

## Casos de uso

- Clasificación de reseñas de producto: enviar el texto de una reseña como `state` y una pregunta tipo "¿describe un defecto?" para obtener la probabilidad de "sí" (en la prueba Q4_K_M del autor, aproximadamente 0,93 para el ejemplo de batería que dejó de cargar).
- Moderación de contenido: puntuar simultáneamente varias preguntas sobre un mismo texto (toxicidad, spam, contenido sensible) en una única pasada gracias a la cabeza de decisión conjunta.
- Inspección visual automatizada: adjuntar imágenes (hasta 32 por petición) junto a preguntas de clasificación, por ejemplo para detectar defectos visibles en fotografías de producto.
- Enrutamiento y triaje en pipelines: usar las probabilidades como señal para decidir si un caso pasa a revisión humana o a un flujo automatizado, integrándolo vía API local en el puerto 8012.
- Extracción de decisiones sobre JSON estructurado: evaluar campos de un JSON (estado de un pedido, categoría de una incidencia) con preguntas definidas y umbrales de probabilidad configurables.
- Asistente local para agentes MCP: conectar un cliente MCP al servidor de Verdict para que un agente consulte decisiones probabilísticas sin salir del Mac.
- Evaluación de riesgo en atención al cliente: estimar la probabilidad de que un mensaje implique reembolso, queja grave o escalado, usando el contexto de conversación como `state`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una comparación de fidelidad de la cuantización: en un M5 Max, el modelo Q4 coincidió en las 21 respuestas principales con la referencia BF16 en 10 casos de texto, JSON, contexto largo e imagen, con una diferencia absoluta máxima de probabilidad de 0,0681.

## Requisitos de hardware

- VRAM/memoria unificada: al menos 36 GB en Apple Silicon para Q4_K_M (48 GB recomendados); la variante IQ1_M apunta a 16 GB pero no está verificada en ese hardware.
- Espacio en disco: 34 GB para los dos archivos de Q4_K_M (33,08 GB + 0,90 GB) más espacio para la app y builds; 23 GB para IQ1_M (incluye una tabla de embeddings de 10,73 GiB que el servidor lee desde disco).
- GPU recomendadas: Apple Silicon (M5 Max probado por el autor); no se indican requisitos para GPU NVIDIA o AMD.
- Requisitos de sistema: macOS 14 o posterior, Xcode 26 o command line tools (Swift 6.2), Git y CMake para compilar Verdict.
- Opciones de despliegue: aplicación Verdict con servidor parcheado (API en el puerto 8012 por defecto), cliente MCP; las builds estándar de llama.cpp pueden no soportar Clef 2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef 2 GGUF (Q4_K_M) | 55,6 B totales (MoE, activos no disponibles) | no disponible | Decisión multimodal (texto/JSON/imagen) | Apache 2.0 | GGUF para llama.cpp/Verdict en Apple Silicon |
| Cloudflare/clef-2 (BF16) | 55,6 B totales | no disponible | Decisión multimodal | Apache 2.0 | Pesos originales en Hugging Face |
| Clef 2 IQ1_M (experimental) | no disponible | no disponible | Decisión solo texto/JSON | Apache 2.0 | GGUF, servidor Verdict parcheado |

No se dispone de información sobre modelos comparables de otras familias con la misma tarea de decisión probabilística conjunta.

## Limitaciones y advertencias

- El modelo no genera chat completions; solo produce probabilidades sobre respuestas permitidas. No debe usarse como modelo conversacional.
- Requiere los parches de Clef 2 de Verdict; las builds estándar de llama.cpp pueden no funcionar.
- La comparación Q4 frente a BF16 es limitada (10 casos) y mide solo acuerdo de conversión; hay que validar con datos propios antes de tomar decisiones.
- La variante IQ1_M es experimental, solo texto/JSON y no está verificada en Mac de 16 GB.
- El contexto máximo del modelo no está documentado; la configuración de ejemplo limita a 2.048 tokens por slot.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un servidor parcheado de Verdict condiciona el despliegue en producción.
- El tamaño del repo (56 GB) y los requisitos de memoria (36-48 GB) excluyen su uso en equipos de gama media.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/py-model/clef-2-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Commit del modelo base: https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Aplicación Verdict: https://github.com/PyModel/verdict
- Pull request de soporte de Clef 2: https://github.com/PyModel/verdict/pull/68
- Ejemplos de uso de Verdict: https://github.com/PyModel/verdict/blob/43ce01b6907b7f6d8c6dcad7d3fc16f1101c8c59/README.md#usage
- Variante IQ1_M: https://huggingface.co/py-model/clef-2-GGUF/blob/main/clef-2-IQ1_M.gguf
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
