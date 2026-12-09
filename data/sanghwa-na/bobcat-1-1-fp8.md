# sanghwa-na/bobcat-1.1-fp8

## Resumen

Bobcat 1.1 FP8 es un checkpoint cuantizado a FP8 del modelo Bobcat 1.1, desarrollado por el proyecto independiente foxl-ai (publicado bajo la cuenta de Hugging Face `sanghwa-na`). No es un modelo generativo al uso: implementa un contrato de "decisiones tipadas" (typed decisions) en el que el usuario envía un estado y una serie de preguntas con respuestas predefinidas, y el modelo devuelve una probabilidad para cada respuesta candidata leída directamente de los logits en la primera posición de respuesta. Nunca genera texto libre.

El modelo parte de Qwen3.8-27B (arquitectura híbrida con atención y Gated DeltaNet, torre de visión y cabeza MTP) sobre el que se ha fusionado un adaptador LoRA de Bobcat 1.1. Este repositorio concreto contiene los pesos BF16 de Bobcat 1.1 cuantizados a FP8_DYNAMIC con llm-compressor 0.14.0, en formato compressed-tensors listo para vLLM, con 27.781 millones de parámetros y 31,3 GB de repositorio.

Su relevancia práctica está en el nicho de clasificación cero-disparo y guardrails: ofrece decisiones cerradas en JSON con latencias de decenas de milisegundos y una pérdida de precisión mínima frente a BF16 (-0,06 puntos sobre 3.188 decisiones de desarrollo). La licencia Apache-2.0 y la disponibilidad del servidor oficial lo hacen desplegable en producción sin fricción legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido basado en Qwen3.8-27B (atención + Gated DeltaNet, torre de visión, cabeza MTP) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible (se documenta una petición de 27K tokens en el Space) |
| Tipos de cuantizacion | FP8_DYNAMIC (float8_e4m3fn, escala por canal de salida, activaciones por token en runtime); pesos BF16 en el modelo base |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 2 shards + `model_mtp.safetensors` en BF16 |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen3.8-27B en la revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`, sobre el que se fusionó el LoRA de Bobcat 1.1. La arquitectura subyacente combina capas de atención con Gated DeltaNet (proyecciones a/b que se mantienen en BF16 tras la cuantización), una torre de visión para entradas image-text-to-text y una cabeza MTP (multi-token prediction) conservada sin cambios en BF16. El modelo no genera texto: el servidor oficial lee los logits de los candidatos ofrecidos en la primera posición de respuesta y los normaliza en probabilidades.

La cuantización se realizó con `scripts/fp8_quantize.py` y llm-compressor 0.14.0 en esquema FP8_DYNAMIC sin datos de calibración: 400 capas Linear en FP8, mientras que `lm_head`, embeddings, torre de visión y proyecciones Gated DeltaNet permanecen en BF16. Según la model card, no se utilizaron salidas de Jev ni de ningún otro modelo profesor para entrenar. Los datos de entrenamiento, evaluación y limitaciones completas se remiten a la model card principal de `sanghwa-na/bobcat-1.1`.

## Capacidades

- Clasificación cero-disparo con respuestas cerradas: devuelve una probabilidad por cada candidato ofrecido, sin generar tokens.
- Decisiones tipadas (typed decisions): contrato JSON cerrado gestionado por el servidor Bobcat, no por vLLM en modo texto.
- Entrada multimodal image-text-to-text (torre de visión conservada en BF16).
- Soporte de guardrails y clasificación de seguridad en pipelines de producción.
- Capacidades multilingües limitadas a inglés y coreano.
- Integración con el SDK oficial `typesafe-sdk` 0.7.1 y con el servidor `bobcat.api_server` sobre vLLM 0.30.0.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido habitual: su contrato es de decisión única por petición.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Guardrails de contenido en producción: el modelo evalúa cada mensaje de usuario contra un conjunto de etiquetas de política (permitido, spam, toxicidad, etc.) y devuelve probabilidades calibradas, lo que permite fijar umbrales y auditar decisiones sin depender de texto generado.
- Enrutamiento de tickets de soporte: con un estado que incluya el texto del ticket y una lista de categorías, el modelo asigna probabilidad a cada categoría en una sola pasada, adecuado para triaje de alto volumen con latencia p50 de 56 ms por decisión (512 tokens, 8 candidatos).
- Clasificación de documentos con contexto largo: la ventana permite peticiones de hasta 27K tokens, útil para contratos, informes o hilos de conversación completos que deben etiquetarse contra un esquema fijo.
- Moderación multimodal: al conservar la torre de visión, puede clasificar pares imagen-texto contra categorías predefinidas, por ejemplo en revisión de contenido subido por usuarios.
- Extracción de decisiones estructuradas en pipelines ETL: sustituye heurísticas por un clasificador cero-disparo que devuelve JSON cerrado y estable, integrable en flujos de datos sin post-procesado de texto libre.
- Evaluación A/B y control de calidad: las probabilidades por candidato permiten medir confianza y detectar casos ambiguos (empates cercanos) para revisión humana, algo que un modelo generativo no ofrece de forma nativa.
- Despliegue en una sola GPU: con 27,7 GiB de pesos FP8 y un pico de 42,1 GiB para peticiones de 27K tokens, cabe en una RTX PRO 6000 o en GPUs de 48 GB, lo que facilita entornos on-premise.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Resultado |
|---|---|---|
| Decisiones de desarrollo (3.188), ruta BF16 sin fusionar | Accuracy | 93,54% |
| Decisiones de desarrollo (3.188), este checkpoint FP8 | Accuracy | 93,48% |
| Decisiones de desarrollo (3.188), este checkpoint FP8 | Task macro | 93,72% |
| Decisiones de desarrollo (3.188), este checkpoint FP8 | Misma respuesta que BF16 | 99,5% |
| Diferencia FP8 - BF16 | Puntos de accuracy | -0,06 [-0,29, +0,16] |
| Casos de workflow TypeSafe (329 preguntas, 20 casos) | Acuerdo con referencia | 91,5% (ruta de evaluación: 92,1%) |

Latencia: 56 ms p50 por decisión (512 tokens, 8 candidatos) en el motor vLLM. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos FP8: 27,7 GiB en memoria según el motor FP8 del Space de Bobcat.
- Pico de memoria: 42,1 GiB para una petición de 27K tokens.
- GPU recomendadas: RTX PRO 6000 (usada en el desarrollo), A100 80 GB, H100, L40S 48 GB; cualquier GPU con al menos 48 GB para contexto largo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) con los pesos FP8 completos; requeriría cuantizaciones adicionales no publicadas en este repositorio.
- Despliegue: vLLM 0.30.0 con `bobcat.api_server` (servidor oficial que implementa el contrato de decisiones tipadas); `vllm serve` directo carga el checkpoint pero solo expone generación de texto.
- Dependencias del servidor: fastapi, uvicorn, scipy, jinja2, tokenizers>=0.21, huggingface_hub, typesafe-sdk==0.7.1.
- Throughput: `--max-num-seqs 128` y `max_num_batched_tokens=16384` en la configuración de referencia; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bobcat 1.1 FP8 | 27,78B | no disponible (27K probados) | Decisiones tipadas, sin generación | Apache-2.0 | Hugging Face, servidor propio |
| Bobcat 1.1 (BF16) | 27,78B | no disponible | Decisiones tipadas, sin generación | Apache-2.0 | Hugging Face |
| Bobcat 1.2 | no disponible | no disponible | Sucesor de Bobcat 1.1 | no disponible | Hugging Face |
| Qwen3.8-27B (base) | 27B aprox. | no disponible | Generación multimodal | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con clasificadores cero-disparo alternativos (por ejemplo, DeBERTa o modelos NLI) en la información proporcionada.

## Limitaciones y advertencias

- No genera texto: cualquier caso de uso que requiera respuestas abiertas queda fuera de su contrato.
- Idiomas limitados a inglés y coreano; el rendimiento en castellano no está documentado.
- Riesgo de alucinación estructural bajo, pero las probabilidades pueden ser poco discriminativas en candidatos semánticamente cercanos: 50 filas presentaron diferencias menores de 0,1 entre las dos respuestas más probables.
- La cuantización FP8 introduce cambios en el 0,5% de las respuestas respecto a BF16, concentrados en empates cercanos; conviene revisar umbrales de decisión.
- El servidor oficial (`bobcat.api_server`) es necesario para el contrato de decisiones tipadas; vLLM estándar no lo implementa.
- Requiere GPU de 48 GB o superior para contexto largo; no cabe en GPUs de consumo de 24 GB.
- Licencia Apache-2.0 permite uso comercial, pero el checkpoint deriva de Qwen3.8-27B y conserva su fichero LICENSE y NOTICE; los datos de entrenamiento mantienen sus propias licencias (ver `THIRD_PARTY.md`).
- Proyecto independiente no afiliado al equipo Qwen ni a TypeSafe AI; se distribuye "as is", sin garantía.
- Existe una versión posterior, Bobcat 1.2, publicada el 2026-10-09; evaluar su adopción antes de fijar 1.1 en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanghwa-na/bobcat-1.1-fp8
- Modelo base: https://huggingface.co/sanghwa-na/bobcat-1.1
- Versión sucesora: https://huggingface.co/sanghwa-na/bobcat-1.2
- Demo en Space: https://huggingface.co/spaces/sanghwa-na/bobcat
- Código en GitHub: https://github.com/foxl-ai/bobcat
- Artículo técnico: https://foxl.ai/blog/bobcat-typed-decisions
