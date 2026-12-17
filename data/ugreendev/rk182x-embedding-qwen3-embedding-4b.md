# UGREENDEV/RK182X-EMBEDDING-Qwen3-Embedding-4B

## Resumen

RK182X-EMBEDDING-Qwen3-Embedding-4B es una conversión a formato RKNN del modelo de embeddings Qwen/Qwen3-Embedding-4B, publicada por UGREENDEV para su ejecución sobre los aceleradores NPU Rockchip RK1820 y RK1828. El modelo original, desarrollado por Alibaba Qwen, es un transformer de 4.000 millones de parámetros especializado en extracción de características (feature-extraction) y generación de embeddings de texto de alta calidad para tareas de recuperación, similitud semántica y clasificación.

La aportación de esta ficha no es un modelo nuevo, sino un artefacto cuantizado (w4a16, pesos en 4 bits y activaciones en 16 bits) empaquetado con el runtime RKNN v1.1.0 para ejecutarse en hardware NPU de bajo consumo. El repositorio ocupa 2,9 GB e incluye una única configuración, `Qwen3-Embedding-4B-w4a16-8-2048`, que emplea 8 núcleos NPU y limita la longitud máxima de texto a 2048 tokens.

Es relevante para desarrolladores que despliegan búsqueda semántica o RAG en dispositivos edge con chips Rockchip RK182X, donde no hay GPU disponible y se necesita una alternativa cuantizada al modelo original en PyTorch/safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-Embedding-4B); empaquetado como RKNN |
| Parámetros totales | 4B (según el modelo base Qwen3-Embedding-4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (límite de la configuración RKNN publicada) |
| Tipos de cuantización | w4a16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (más los términos de licencia de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (runtime v1.1.0); el repositorio también incluye tags GGUF, aunque la configuración publicada es RKNN |
| Tamaño del repositorio | 2,9 GB |
| Chips soportados | RK1820, RK1828 |
| Núcleos NPU | 8 |
| Versión de runtime | RKNN v1.1.0 |
| Pipeline | feature-extraction |
| Modelo base | Qwen/Qwen3-Embedding-4B |

## Arquitectura y entrenamiento

El artefacto es una conversión del modelo Qwen/Qwen3-Embedding-4B, un transformer denso de 4.000 millones de parámetros entrenado por Qwen para generar representaciones vectoriales de texto. La conversión a RKNN aplica cuantización w4a16 y compila el grafo para ejecutarse en los núcleos NPU de los chips Rockchip RK1820 y RK1828, con una ventana máxima de 2048 tokens.

La información proporcionada no detalla el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF/DPO o técnicas de destilación). Tampoco se documentan innovaciones técnicas específicas de la conversión RKNN más allá de la cuantización w4a16 y el uso de 8 núcleos NPU. El repositorio incluye checksums SHA-256 (`SHA256SUMS`) para verificar la integridad de los ficheros antes del despliegue.

## Capacidades

- Generación de embeddings de texto para extracción de características (pipeline `feature-extraction`).
- Recuperación semántica y búsqueda por similitud vectorial.
- Clasificación y agrupamiento de textos a partir de representaciones vectoriales.
- Soporte de textos de hasta 2048 tokens por entrada en la configuración publicada.
- Ejecución en NPU Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking: el modelo es exclusivamente de embeddings.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica en dispositivos edge: el modelo genera embeddings de consultas y documentos en el propio dispositivo con chips RK1820/RK1828, permitiendo búsqueda vectorial local sin depender de la nube y con un límite de 2048 tokens por fragmento.
- RAG embebido en hardware Rockchip: indexación y recuperación de fragmentos de documentación en equipos con NPU RK182X, usando la cuantización w4a16 para reducir el consumo de memoria frente al modelo original en 16 bits.
- Clasificación de textos en el dispositivo: generación de embeddings para alimentar clasificadores ligeros (por ejemplo, enrutamiento de tickets o etiquetado de contenidos) en entornos sin GPU.
- Deduplicación y agrupamiento de documentos: cálculo de similitud coseno entre embeddings para detectar duplicados o agrupar contenidos en pipelines locales.
- Recomendación de contenidos: representación vectorial de ítems y usuarios para sistemas de recomendación de baja latencia ejecutados en el propio dispositivo.
- Filtrado semántico en preprocesado de datos: cálculo de embeddings para filtrar o priorizar registros antes de enviarlos a un modelo generativo mayor, reduciendo coste y ancho de banda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 2,9 GB; la configuración w4a16 reduce el peso de los 4B parámetros, aunque no se detalla el consumo exacto en memoria durante la inferencia.
- Hardware objetivo: NPU Rockchip RK1820 y RK1828 (8 núcleos NPU), con RKNN Runtime v1.1.0 y driver compatible. Verificar la versión en el dispositivo con `rknn-smi -v`.
- GPU: no aplica; el artefacto está compilado para NPU Rockchip, no para GPU NVIDIA/AMD.
- Consumer GPU: no disponible para este formato; para ejecutar el modelo base Qwen3-Embedding-4B en GPU sería necesario usar los pesos originales en safetensors, no este paquete RKNN.
- Despliegue: RKNN Runtime v1.1.0 sobre chips RK182X. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-EMBEDDING-Qwen3-Embedding-4B (este) | 4B | 2048 tokens (config. RKNN) | RKNN w4a16 | Apache 2.0 | Hugging Face (UGREENDEV) |
| Qwen/Qwen3-Embedding-4B (base) | 4B | no disponible en esta ficha | safetensors | Apache 2.0 | Hugging Face (Qwen) |
| Alternativas de embeddings de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base Qwen/Qwen3-Embedding-4B: este artefacto es una versión cuantizada (w4a16) y compilada para NPU Rockchip, con la ventana limitada a 2048 tokens en la configuración publicada. No se dispone de datos de rendimiento comparativo ni de otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está compilado exclusivamente para chips Rockchip RK1820 y RK1828; no es ejecutable en GPU, CPU genérica ni otros aceleradores sin reconversión.
- Requiere RKNN Runtime v1.1.0 y driver compatible; versiones distintas pueden provocar fallos. Comprobar con `rknn-smi -v`.
- La ventana de contexto está limitada a 2048 tokens en la configuración publicada, lo que restringe el tamaño de los fragmentos indexados.
- La cuantización w4a16 puede degradar la calidad de los embeddings frente al modelo base en 16 bits; no se publican métricas que cuantifiquen esta pérdida.
- Los ficheros de una configuración deben usarse conjuntamente; mezclar versiones o configuraciones puede invalidar los checksums SHA-256.
- Licencia Apache 2.0 para el modelo base, pero se aplican además los términos de licencia de RKNN Toolkit y RKNN Runtime, que deben revisarse antes de uso comercial.
- No se documentan idiomas soportados ni sesgos conocidos; al ser un modelo de embeddings, no genera texto y no aplica el riesgo de alucinación típico de modelos generativos, aunque sí puede producir representaciones sesgadas heredadas del modelo base.
- El número de descargas (153) y likes (0) indica un artefacto poco validado por la comunidad; conviene verificar su funcionamiento en el hardware objetivo antes de llevarlo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-EMBEDDING-Qwen3-Embedding-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
