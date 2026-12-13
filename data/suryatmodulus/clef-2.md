# suryatmodulus/clef-2

## Resumen

Clef-2 es un modelo multimodal de decisión desarrollado por suryatmodulus (con referencia a Cloudflare en la model card). A diferencia de un LLM generativo convencional, Clef-2 no produce texto libre: recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas y devuelve, en un único forward pass, probabilidades para cada una de las opciones permitidas. Esto elimina por completo la necesidad de parsear la salida y reduce la latencia en pipelines de decisión estructurada.

El modelo se construye sobre el backbone Qwen4-35B-A3B (un MoE de 35.000 millones de parámetros totales con 3.000 millones activos) en BF16, incluyendo su encoder de visión, al que se añade una cabeza transformer ("joint schema head") que lee los estados ocultos finales del backbone y puntúa conjuntamente las opciones de todas las preguntas del esquema. El resultado es un logit por opción permitida; aplicando softmax por pregunta se obtienen las probabilidades.

Es relevante porque propone un paradigma distinto al de los LLM con function calling: en lugar de generar y parsear, clasifica directamente sobre un espacio cerrado de respuestas tipadas (`choice`, `score`, `noul`), lo que encaja en enrutamiento, triaje, extracción estructurada y evaluación de contratos. La licencia es Apache-2.0 y el repo ocupa 113,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4-35B-A3B) + joint schema head (transformer) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B (según nomenclatura A3B del backbone; no confirmado en la model card) |
| Longitud de contexto | 16.384 tokens por defecto (`max_length` de `encode_record`); no se especifica máximo del backbone |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (backbone + `joint_head.safetensors`), más código Python y tokenizer Qwen4 |

## Arquitectura y entrenamiento

Clef-2 combina un backbone multimodal Qwen4-35B-A3B (arquitectura MoE con encoder de visión) con una cabeza específica denominada "joint schema head". Esta cabeza es un transformer que consume los estados ocultos finales del backbone y puntúa de forma conjunta las opciones de todas las preguntas del esquema, produciendo un logit por opción permitida. El modelo soporta tres tipos de pregunta: `choice` (selección entre opciones con criterios), `score` (puntuación ordinal sobre una leyenda) y `noul` (probabilidad de verdadero/falso). El proceso de inferencia es de un solo paso, sin generación autoregresiva ni parsing posterior.

No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF/DPO. La model card menciona que las puntuaciones de replay mostradas no constituyen una medición de calidad multimodal. El código de carga e inferencia (`joint_schema_model.py`) incluye utilidades de codificación de registros, batching y la interfaz `systemone` compatible con Jev/SystemOne. Se anuncia soporte de SGLang como "coming soon".

## Capacidades

- Decisión estructurada sobre esquemas tipados: devuelve probabilidades por opción en un único forward pass.
- Tres tipos de pregunta: `choice` (clasificación entre opciones), `score` (puntuación ordinal) y `noul` (verdadero/falso con probabilidad).
- Entrada multimodal: texto, JSON, imágenes (PIL) y vídeo (arrays de frames), con procesador Qwen4 compartido.
- Mezcla de registros de texto e imagen en el mismo batch.
- Interfaz `systemone` (Jev/SystemOne) con respuestas por ID de pregunta, confianza y probabilidades.
- Sin generación de texto libre: no requiere output parsing ni validación de formato.
- Soporte de tool calling implícito vía clasificación de opciones (p. ej. selección de herramienta o departamento).
- Capacidades multilingües: no disponible (no se declaran idiomas).

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar cada mensaje entrante en un departamento (`choice`) y estimar urgencia (`score`) en una sola pasada, sustituyendo a un LLM generativo con parsing posterior.
- Triaje de incidencias: dado un estado en JSON con logs y metadatos, decidir si hay caída de servicio (`noul`) y asignar severidad (`score`), con probabilidades auditables por pregunta.
- Extracción estructurada de facturas: pasar un JSON de factura o una imagen del recibo y obtener estados (`paid`/`overdue`/`draft`) y comprobaciones booleanas (`total > 1000 USD`) con confianza asociada.
- Selección de herramienta en agentes: usar `choice` sobre un catálogo de tools para elegir la llamada correcta sin generar texto intermedio, integrándose en pipelines de agentes con latencia baja.
- Evaluación de contratos: clasificar cláusulas y comprobar implicaciones (ContractNLI) sobre documentos largos, aprovechando la ventana de 16.384 tokens.
- Moderación y clasificación de contenido: etiquetar imágenes o texto en categorías cerradas con `choice`, obteniendo distribuciones de probabilidad para umbrales configurables.
- Automatización de back-office: validar formularios y documentos escaneados con preguntas booleanas y de puntuación, sin necesidad de un LLM generativo ni de post-procesado.

## Benchmarks y rendimiento

Resultados de la benchmark interna pública Decision Index, según la model card:

| Benchmark | Clef-2 | Clef | Baseten Bison 1 | LiquidAI D1.3 Ultra |
|---|---|---|---|---|
| BFCL (case exact accuracy) | 99.4 | 98.5 | 98.1 | 97.6 |
| ToolRet (nDCG@10) | 65.3 | 69.1 | 72.9 | 69.3 |
| API-Bank (accuracy) | 94.9 | 91.9 | 89.2 | 87.8 |
| BANKING77 (macro-F1) | 96.0 | 94.1 | 92.4 | 92.1 |
| CLINC150+OOS (macro-F1) | 99.0 | 97.4 | 97.5 | 94.4 |
| RouterBench (selected quality) | 80.0 | 79.7 | 79.8 | 79.5 |
| Home appliance simulator (case exact accuracy) | 87.5 | 80.7 | 100.0 | 84.1 |
| SGD/SGD-X (macro-F1) | 44.7 | 43.8 | 73.4 | 73.0 |
| ContractNLI (macro-F1) | 84.5 | 81.4 | 86.2 | 84.7 |
| ANLI | no disponible | no disponible | no disponible | no disponible |

Clef-2 lidera en BFCL, API-Bank, BANKING77, CLINC150+OOS, RouterBench y ContractNLI, pero queda por detrás en ToolRet, Home appliance simulator y SGD/SGD-X. La model card advierte que las puntuaciones de replay no miden calidad multimodal.

## Requisitos de hardware

- VRAM estimada: el repo pesa 113,9 GB en BF16; la inferencia completa requiere del orden de 110-120 GB de VRAM, lo que implica GPUs de 80 GB en paralelo o una H200/B200.
- GPU recomendadas: H100 80 GB (x2 para el backbone completo), H200, B200; A100 80 GB en paralelo. No cabe en RTX 4090 de 24 GB sin cuantización, que no está documentada.
- Consumer GPU: no cabe en GPUs de consumo en BF16; no se ofrecen pesos GGUF ni cuantizados.
- Opciones de despliegue: transformers con `load_release_model` (soporta `offload_ngram_to_cpu`), SGLang "coming soon", interfaz `systemone`/Jev. No se documenta vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 | 56,8B totales (3B activos) | 16.384 tokens | Decisión estructurada multimodal | Apache-2.0 | Hugging Face |
| Clef | no disponible | no disponible | Decisión estructurada | Apache-2.0 | Hugging Face (Cloudflare/clef) |
| Baseten Bison 1 | no disponible | no disponible | Decisión estructurada | no disponible | no disponible |
| LiquidAI D1.3 Ultra | no disponible | no disponible | Decisión estructurada | no disponible | no disponible |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No genera texto libre: no es apto para tareas de generación abierta, resumen o diálogo; su salida es siempre una distribución sobre opciones predefinidas.
- Las opciones deben especificarse de antemano en el esquema; el modelo no descubre categorías nuevas.
- Riesgo de sesgo y alucinación en la asignación de probabilidades: no se documentan evaluaciones de sesgo.
- Idiomas soportados no declarados; el rendimiento fuera del inglés es incierto.
- Ventana de 16.384 tokens por defecto, inferior a la de muchos LLM actuales; documentos largos requieren truncado o segmentación.
- Requisitos de hardware elevados (BF16, ~114 GB); sin cuantizaciones publicadas.
- La model card advierte que las puntuaciones de replay no miden calidad multimodal; la evaluación visual y de vídeo es limitada en la documentación.
- Soporte de SGLang aún no disponible.
- Aunque la licencia es Apache-2.0, conviene revisar la licencia del backbone Qwen4-35B-A3B para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/suryatmodulus/clef-2
- Modelo Clef original: https://huggingface.co/Cloudflare/clef
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
