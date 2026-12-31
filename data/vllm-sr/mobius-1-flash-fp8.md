# vllm-sr/mobius-1-flash-FP8

## Resumen
MOBIUS-1 Flash FP8 es la variante cuantizada en FP8 de MOBIUS-1 Flash, un modelo de decisión multimodal desarrollado por vllm-sr que no genera texto libre, sino respuestas estructuradas con probabilidades de confianza a preguntas tipificadas. Acepta como entrada texto, imágenes, vídeo y PDF, y resuelve tareas de elección, sí/no, puntuación, extracción, spans, verificación, relaciones, cajas y seguimiento. Su arquitectura, denominada loop-transformer, se organiza en tres bucles de cuatro capas que se ejecutan dos veces con los mismos pesos sobre un núcleo congelado y seis extensiones.

El modelo se distribuía como pesos FP8 de 9,2 GiB, lo que permitía cargar el núcleo y las seis extensiones (11,8 GiB en total) en una GPU de 16 GB. Según la model card, obtiene un 92,8 % de acierto en el Decision Bench (994 de 1.071) y responde 64 preguntas sobre un mismo texto en 222 ms en una AMD Instinct MI325X. La relevancia práctica está en su uso como capa de enrutamiento y extracción dentro de pipelines de IA: da decisiones deterministas y con probabilidades en lugar de texto ambiguo, lo que resulta útil para clasificación, enrutado de peticiones y extracción de información sin necesidad de un LLM generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop-transformer (3 bucles de 4 capas ejecutados 2 veces con los mismos pesos) con extensiones sobre un núcleo congelado; soporte multimodal (texto, imagen, vídeo, PDF) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (esta variante); exists versión BF16 y versión INT4 del mismo modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 10,8 GB; pesos FP8 de 9,2 GiB) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura propia denominada loop-transformer: tres bucles de cuatro capas se ejecutan dos veces compartiendo los mismos pesos, con una lectura única del estado y una rama específica para cada tipo de pregunta. Sobre el núcleo congelado se añaden seis extensiones que amplían las capacidades de percepción y decisión. El modelo base es `vllm-sr/mobius-1-flash`, y esta variante es una cuantización FP8 del mismo.

No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. La model card sí incluye métricas internas de evaluación: un 92,8 % de acierto en su Decision Bench (994 de 1.071) y un 99 % de coincidencia con BF16 en 49.971 preguntas propias. No se aportan detalles sobre el proceso de cuantización FP8 más allá de la referencia a la librería `compressed-tensors` y al requisito de `custom_code` (`trust_remote_code=True`).

## Capacidades
- Decisión multimodal con respuestas estructuradas y probabilidades: elección, sí/no (`noul`), puntuación, extracción, span, verificación, relación, caja y seguimiento (`Box`, `Track`).
- Procesamiento de entradas de texto, imagen, vídeo y PDF en la misma llamada de decisión.
- Clasificación zero-shot y extracción de información mediante criterios definidos por el usuario.
- Detección de objetos y token-classification, según los tags del modelo.
- Capacidad de responder múltiples preguntas sobre un mismo estado de entrada (64 preguntas sobre un texto en 222 ms en MI325X).
- Integración con vLLM Semantic Router para servir el modelo mediante API HTTP (`/v1/decisions`).
- No se describe generación de texto libre ni comportamiento de chat conversacional.

## Casos de uso
- Enrutado de soporte al cliente: el modelo evalúa el mensaje del usuario y devuelve la cola o equipo adecuado con probabilidades (por ejemplo, `returns` con confianza 0,987), lo que permite derivar tickets automáticamente sin un LLM generativo.
- Detección de sentimiento o escalado: una pregunta de tipo `noul` sobre si el cliente está molesto devuelve una probabilidad de sí, utilizable para priorizar tickets.
- Extracción de información de PDF: las tareas de extracción y selección de span permiten recuperar campos concretos de facturas o contratos indicando el criterio en la propia pregunta.
- Verificación de contenido: comprobar si una afirmación o un campo de un documento satisface un criterio dado, útil en revisión documental.
- Análisis de vídeo y objeto: las extensiones de cajas y seguimiento permiten localizar y rastrear objetos en secuencias de vídeo dentro de tus propios pipelines.
- Enrutado semántico en plataformas de IA: integrado en vLLM Semantic Router, decide qué modelo o herramienta debe atender cada petición con latencias del orden de decenas de milisegundos.
- Clasificación y etiquetado a escala: procesamiento por lotes de textos e imágenes con criterios jerárquicos, con la variante FP8 para caber en GPUs de 16 GB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento disponibles, autocontenidos en la model card y no comparables con terceros, son los siguientes:

| Metrica | Valor |
|---|---|
| Acierto en Decision Bench (interna) | 92,8 % (994 de 1.071) |
| Coincidencia con BF16 | 99 % en 49.971 preguntas internas |
| Latencia de 64 preguntas sobre un texto | 222 ms en AMD Instinct MI325X |
| Memoria de pesos | 9,2 GiB (kernel + seis extensiones: 11,8 GiB) |

## Requisitos de hardware
- VRAM: los pesos FP8 ocupan 9,2 GiB; con las seis extensiones cargadas, 11,8 GiB. La model card indica que cabe en una GPU de 16 GB con las extensiones activas.
- GPU recomendadas: la model card demuestra funcionamiento en AMD Instinct MI325X con ROCm; se menciona compatibilidad con `device_map="cuda"`. Para GPUs NVIDIA con FP8 se asume hardware compatible (H100, L40S, RTX 4090/5090); no se especifica en la información disponible.
- Consumer GPU: sí, cabe en tarjetas de 16 GB según la model card; no se detalla qué modelos concretos se han probado.
- Despliegue: Transformers (>=5.17, con `trust_remote_code=True`) para pruebas; vLLM Semantic Router para servicio con API HTTP; soporte nativo anunciado como trabajo en curso para vLLM, SGLang, Ollama, llama.cpp y Transformers.
- Latencia y throughput: 64 respuestas sobre un texto en 222 ms en MI325X; no hay datos de throughput para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOBIUS-1 Flash FP8 | no disponible | no disponible | Decisiones multimodales estructuradas (texto, imagen, vídeo, PDF) | Apache-2.0 | Hugging Face, vllm-sr |
| MOBIUS-1 Flash (BF16) | no disponible | no disponible | Igual que FP8, en precisión completa | Apache-2.0 | Hugging Face |
| MOBIUS-1 Flash INT4 | no disponible | no disponible | Igual, cuantizado en 4 bits | Apache-2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de terceros en la información proporcionada. No se recomienda comparar directamente con LLMs generativos, ya que el modelo resuelve tareas de clasificación y extracción con salida estructurada, no generación libre.

## Limitaciones y advertencias
- El recuento de parámetros no está verificado y no se debe inferir el tamaño del modelo a partir de él.
- No hay información sobre idiomas soportados: el rendimiento en lenguas distintas del inglés (incluido el español) no está documentado.
- Riesgo de sesgo desconocido: no se describe la composición del dataset de entrenamiento ni auditorías de sesgo.
- Riesgo de alucinación: mitiga parte del problema al devolver probabilidades por caso, pero las puntuaciones de confianza pueden estar mal calibradas fuera de los dominios evaluados; la propia model card solo reporta la exactitud en su benchmark interno.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código no auditado del autor.
- La cuantización FP8 mantiene el 99 % de coincidencia con BF16 según el autor, pero ese dato procede de un conjunto interno y no de una evaluación independiente.
- El funcionamiento como modelo servido depende de vLLM Semantic Router; el soporte nativo en vLLM, SGLang, Ollama o llama.cpp está anunciado como trabajo en curso y no está confirmado como disponible.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene revisar el archivo NOTICE por requisitos de atribución.

## Enlaces
- Hugging Face (FP8): https://huggingface.co/vllm-sr/mobius-1-flash-FP8
- Modelo base (BF16): https://huggingface.co/vllm-sr/mobius-1-flash
- Versión INT4: https://huggingface.co/vllm-sr/mobius-1-flash-INT4
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/vllm-sr/mobius-1-flash
- Colección MOBIUS: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- Repositorio de vLLM Semantic Router: https://github.com/vllm-project/semantic-router
- Issue de seguimiento de soporte nativo: https://github.com/vllm-project/semantic-router/issues/10366
- Documentación de MOBIUS-1 Flash: https://vllm-sr.ai/docs/model-runtime/supported-models/mobius/mobius-1-flash
- LICENCIA: https://huggingface.co/vllm-sr/mobius-1-flash-FP8/blob/main/LICENSE
- NOTICE: https://huggingface.co/vllm-sr/mobius-1-flash-FP8/blob/main/NOTICE
