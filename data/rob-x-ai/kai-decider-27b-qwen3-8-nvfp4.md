# rob-x-ai/kai-decider-27b-qwen3.8-NVFP4

## Resumen

kai-decider-27b-qwen3.8 NVFP4 es una cuantización en NVFP4 del modelo de decisión kai-decider-27b-qwen3.8, publicada por el usuario rob-x-ai sobre el modelo base de kroonen-ai. No es un modelo generativo al uso: lee un estado (texto libre o JSON) junto con preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción, por lo que su pipeline declarado es `text-classification` y no `text-generation`. Está pensado para integrarse mediante endpoints dedicados (`POST /v1/systemone`) en vLLM 0.35.0 o SGLang 1.0.0.

La cuantización emplea NVIDIA ModelOpt 0.48.0 con formato NVFP4: las capas lineales guardan pesos y activaciones en coma flotante de 4 bits con una escala FP8 por cada 16 valores, mientras que los embeddings, la cabeza de salida y el resto de módulos listados en `hf_quant_config.json` permanecen en bf16, igual que la caché KV. El resultado ocupa 19,7 GB, lo que permite servirlo en una única GPU Blackwell como la RTX PRO 6000. La calibración se hizo con 512 prompts del propio conjunto de entrenamiento del modelo base (kroonen-ai/kai-decider-data).

El interés actual del modelo es doble: por un lado, demuestra un flujo de cuantización NVFP4 para modelos de decisión servidos en producción con vLLM y SGLang; por otro, la model card documenta con detalle la degradación introducida por la cuantización frente a bf16, separando el efecto del motor de inferencia del efecto de la propia cuantización. El modelo base tiene 15.193.246.960 parámetros reales según los safetensors, a pesar del "27b" del nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5), modelo de decisión con cabecera de probabilidad por opción |
| Parametros totales | 15.193.246.960 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de servicio) |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones de capas lineales en FP4 con escala FP8 por bloque de 16); embeddings, cabeza de salida y caché KV en bf16 |
| Idiomas soportados | en |
| Licencia | muse-spark-open (licencia "other", enlace en el repositorio) |
| Formato de pesos | safetensors (19,8 GB de repositorio; 19,7 GB de pesos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia qwen3_5 con 15.193 millones de parámetros, adaptado como modelo de decisión: en lugar de generar texto libre, recibe un estado y un conjunto de preguntas tipadas y produce una distribución de probabilidad sobre las opciones de cada pregunta. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; indica únicamente que el conjunto de datos es kroonen-ai/kai-decider-data y que se aplicaron comprobaciones de contaminación contra los benchmarks públicos (descartando 45.385 filas por coincidencia exacta, MinHash con umbral 0,7 sobre 5-gramas de caracteres o cualquier secuencia compartida de 13 palabras).

La innovación técnica de esta publicación es la cuantización NVFP4 realizada con NVIDIA ModelOpt 0.48.0 (`hf_ptq.py --qformat nvfp4 --kv_cache_qformat none`), calibrada con 512 prompts del conjunto de entrenamiento. La cuantización afecta solo a las capas lineales; embeddings, cabeza de salida y caché KV se mantienen en bf16. El autor documenta que los motores vLLM y SGLang construyen su propio prompt de decisión a partir de la plantilla de chat, en lugar de usar el `decision_template.jinja` del repositorio, lo que provoca divergencias de respuesta de aproximadamente una pregunta de cada diez en Typed Decisions, también con los pesos bf16.

## Capacidades

- Clasificación y decisión sobre estados: responde preguntas de tipo `choice` (elegir entre criterios), `noul` (sí/no) y `score` (puntuación), devolviendo una probabilidad por opción.
- Enrutamiento de tickets y clasificación de intenciones: la propia model card muestra un ejemplo de ticket de atención al cliente con preguntas de reembolso y equipo responsable.
- Evaluación de decisiones tipadas sobre estados en texto libre o JSON.
- Servicio mediante endpoint dedicado `POST /v1/systemone` en vLLM 0.35.0 y SGLang 1.0.0.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada; el modelo está diseñado para responder preguntas de decisión, no para razonamiento generativo.
- Capacidades multilingües: solo inglés (`language: en`).
- Capacidades especiales: modo "thinking" desactivable mediante `enable_thinking: false` en la plantilla de chat (etiquetas think); decodificación con `raw_logprobs` en vLLM para obtener las probabilidades por opción.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un ticket, el modelo devuelve la probabilidad de cada equipo o categoría mediante preguntas `choice`, lo que permite umbrales de confianza y derivación a revisión humana cuando la probabilidad máxima es baja.
- Clasificación binaria de solicitudes (reembolsos, cancelaciones, escalados): las preguntas `noul` devuelven directamente la probabilidad de "sí", adecuada para automatizar decisiones simples con un punto de corte configurable.
- Puntuación de riesgo o prioridad: las preguntas `score` permiten obtener una puntuación probabilística sobre estados estructurados en JSON, útil en triaje de incidencias o scoring de leads.
- Moderación y etiquetado de contenido: el modelo base se entrenó con datasets como Civil Comments y GoEmotions según la model card, por lo que puede usarse para clasificar sentimiento, emoción o toxicidad en pipelines de moderación, siempre verificando el comportamiento en el dominio propio.
- Validación de contratos y cláusulas: con estados en JSON y preguntas tipadas puede evaluar condiciones sobre documentos estructurados, un caso alineado con los benchmarks CUAD y ContractNLI que aparecen en la model card.
- Despliegue de bajo coste en GPU Blackwell: al ocupar 19,7 GB en NVFP4, cabe en una RTX PRO 6000 y permite servir un modelo de 15.000 millones de parámetros con contexto de 32.768 tokens y hasta 256 secuencias concurrentes en vLLM o SGLang.
- Evaluación comparativa de motores de inferencia: sirve como banco de pruebas para medir la concordancia entre transformers, vLLM y SGLang en tareas de decisión con logprobs.

## Benchmarks y rendimiento

La model card compara la cuantización NVFP4 servida en vLLM 0.35.0 y SGLang 1.0.0 frente a los resultados de evaluación del modelo bf16 en transformers, sobre las mismas preguntas (40 de OpenDecisions, 40 de JevBench y 1.000 de Typed Decisions; la precisión del modelo en Typed Decisions es 0,718).

| Metrica | bf16 (transformers) | NVFP4 + vLLM 0.35.0 | NVFP4 + SGLang 1.0.0 |
|---|---|---|---|
| Concordancia opción top en OpenDecisions | referencia | 100% | 100% |
| Concordancia opción top en JevBench | referencia | 97,5% | 97,5% |
| Concordancia opción top en Typed Decisions | referencia | 88,4% | 87,6% |
| Precisión en Typed Decisions | 0,718 | 0,714 | 0,699 |

El autor señala que los pesos bf16 servidos por los mismos motores concuerdan solo en el 89,9% (vLLM) y el 90,2% (SGLang) de las preguntas de Typed Decisions, de modo que la mayor parte de la brecha procede del prompt de decisión propio de los motores y no de la cuantización NVFP4. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,7 GB de pesos; con caché KV en bf16 y contexto de 32.768 tokens, el consumo total depende del número de secuencias concurrentes (los ejemplos usan `--max-num-seqs 256` y `--mem-fraction-static 0.85`).
- GPU recomendadas: NVIDIA Blackwell, como la RTX PRO 6000 empleada en las pruebas; el formato NVFP4 requiere soporte de FP4 nativo, por lo que no es apto para GPUs anteriores sin emulación.
- ¿Cabe en GPU de consumo? No consta en la información disponible; el requisito de arquitectura Blackwell limita los modelos compatibles.
- Opciones de despliegue: vLLM 0.35.0 (con `--logprobs-mode raw_logprobs`) y SGLang 1.0.0 mediante `POST /v1/systemone`; para respuestas idénticas a la evaluación del modelo, transformers sobre el modelo bf16, o llama.cpp y Ollama sobre la versión GGUF (rob-x-ai/kai-decider-27b-qwen3.8-GGUF).
- Latencia y throughput: no disponible en la información proporcionada; solo se documentan configuraciones de concurrencia (256 secuencias) y fracción de memoria estática (0,85 en SGLang).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rob-x-ai/kai-decider-27b-qwen3.8-NVFP4 | 15.193 M | 32.768 | NVFP4 (safetensors) | muse-spark-open | Hugging Face, vLLM, SGLang |
| kroonen-ai/kai-decider-27b-qwen3.8 (bf16) | 15.193 M | 32.768 | bf16 (safetensors) | muse-spark-open | Hugging Face, transformers |
| rob-x-ai/kai-decider-27b-qwen3.8-GGUF | 15.193 M | no disponible | GGUF (cuantizaciones GGUF) | muse-spark-open | Hugging Face, llama.cpp, Ollama |

No se dispone de información sobre otros modelos de decisión comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no se garantiza comportamiento en castellano ni en otros idiomas.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso; está limitado a preguntas tipadas con opciones predefinidas.
- La cuantización NVFP4 reduce la concordancia con el modelo bf16 en Typed Decisions (88,4% en vLLM, 87,6% en SGLang) y la precisión baja de 0,718 a 0,714 y 0,699 respectivamente.
- Los motores vLLM y SGLang generan su propio prompt de decisión, lo que provoca divergencias de aproximadamente una de cada diez preguntas de Typed Decisions incluso con pesos bf16; para reproducir la evaluación del autor hay que usar transformers sobre el modelo bf16.
- Requiere GPUs NVIDIA Blackwell con soporte FP4; no es desplegable en arquitecturas anteriores con este formato.
- La licencia muse-spark-open es de tipo "other"; hay que revisar el archivo LICENSE-MUSE-SPARK-OPEN.md antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: no documentado en la información proporcionada; el modelo base se entrenó con datasets públicos que pueden introducir sesgos de dominio (soporte, moderación, contratos).
- La model card advierte de solapamiento a nivel de fuente con datasets públicos usados por los benchmarks, aunque los ítems concretos de los benchmarks fueron eliminados del entrenamiento (45.385 filas descartadas).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-NVFP4
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8
- Versión GGUF: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-GGUF
- Dataset de calibración y entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-NVFP4/blob/main/LICENSE-MUSE-SPARK-OPEN.md
