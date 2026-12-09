# rob-x-ai/kai-decider-31b-gemma4-NVFP4

## Resumen

kai-decider-31b-gemma4-NVFP4 es una cuantización NVFP4 del modelo de decisión kroonen-ai/kai-decider-31b-gemma4, publicada por rob-x-ai. No es un modelo generativo al uso: lee un estado (texto libre) y un conjunto de preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción, lo que lo sitúa en la categoría de clasificación de texto y toma de decisiones estructurada. Está construido sobre la familia Gemma 4 y empaquetado con NVIDIA ModelOpt 0.48.0 para GPUs Blackwell.

El interés técnico está en el formato de compresión: las capas lineales almacenan pesos y activaciones en coma flotante de 4 bits con una escala FP8 por cada 16 valores, mientras que los embeddings, la cabeza de salida y el KV cache permanecen en bf16. El resultado es un repo de 20,5 GB y 16.629.722.672 parámetros reales según safetensors, servible en vLLM 0.35.0 y SGLang 1.0.0 mediante un endpoint dedicado `POST /v1/systemone`.

La relevancia es doble: demuestra que la cuantización NVFP4 es viable en producción para tareas de decisión con pérdida mínima (acuerdo del 91,1 % en Typed Decisions frente al bf16 en transformers) y expone una advertencia importante sobre las diferencias de prompt entre motores de inferencia y la plantilla propia del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Gemma 4 (capas lineales cuantizadas NVFP4) |
| Parametros totales | 16.629.722.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración de servicio en vLLM y SGLang) |
| Tipos de cuantizacion | NVFP4 (W4A4 con escala FP8 por bloque de 16); embeddings, cabeza de salida y KV cache en bf16; también existe variante GGUF publicada por el mismo autor |
| Idiomas soportados | en |
| Licencia | muse-spark-open (licencia "other", enlace en el repo) |
| Formato de pesos | safetensors (con `hf_quant_config.json` de ModelOpt); variante GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base es kroonen-ai/kai-decider-31b-gemma4, un transformer denso de la familia Gemma 4 adaptado como modelo de decisión. Esta versión NVFP4 no reentrena el modelo: aplica post-training quantization (PTQ) con NVIDIA ModelOpt 0.48.0 mediante `hf_ptq.py --qformat nvfp4 --kv_cache_qformat none`, calibrando sobre 512 prompts del propio conjunto de entrenamiento del modelo (kroonen-ai/kai-decider-data). Solo se cuantizan las capas lineales; el resto de módulos listados en `hf_quant_config.json`, incluidas las embeddings, la cabeza de salida y el KV cache, permanecen en bf16.

El autor documenta un proceso de limpieza de benchmarks en el modelo base: antes del entrenamiento, cada fila se comparó contra todos los ítems de los benchmarks públicos reportados (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y la suite Decision Index 0.3) mediante hash exacto, MinHash de 5-gramas de caracteres con umbral 0,7 y coincidencia de secuencias de 13 palabras. Se descartaron 45.385 filas. Persiste solapamiento a nivel de fuente con datasets públicos (ARC, BANKING77, CLINC150, CUAD, GoEmotions, HelpSteer2, HoVer, MASSIVE, entre otros) que constituyen la base de dichos benchmarks.

## Capacidades

- Clasificación y decisión estructurada: dado un estado y preguntas tipadas, devuelve una distribución de probabilidad sobre opciones.
- Tres tipos de pregunta: `choice` (selección entre criterios con descripción), `noul` (sí/no) y `score` (puntuación).
- Razonamiento multi-pregunta: resuelve varias preguntas sobre el mismo estado en una sola llamada.
- Servicio mediante endpoint especializado `/v1/systemone` en vLLM y SGLang.
- Modo thinking desactivable vía `enable_thinking: false` en la plantilla de chat.
- Capacidad multilingüe: no disponible (solo inglés declarado).
- Tool calling, agentes y visión: no disponible en la información proporcionada.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del ticket y devuelve la probabilidad de cada equipo destinatario (billing, shipping, tech) mediante una pregunta `choice`, como ilustra el ejemplo de la model card.
- Detección de solicitud de reembolso: con una pregunta `noul` sobre el estado del ticket se obtiene la probabilidad de que el cliente pida devolución, apto para triaje automático previo a un agente humano.
- Verificación de afirmaciones: el modelo base se evalúa en HoVer y puede usarse para puntuar la veracidad de una afirmación contra un contexto dado.
- Clasificación de intenciones en asistentes conversacionales: aprovecha su entrenamiento sobre BANKING77, CLINC150 y MASSIVE para asignar intención a cada turno del usuario.
- Moderación y análisis de sentimiento: con estados de texto libre y preguntas de tipo `score` sobre toxicidad o emoción, útil en pipelines de moderación de comunidades.
- Preferencia de respuestas: dado un par de respuestas candidatas, el modelo puede puntuar cuál es preferible, reutilizable en pipelines de evaluación o anotación de datos.
- Decisión con contexto largo: con 32.768 tokens de ventana puede procesar contratos o hilos de conversación completos antes de emitir la decisión (CUAD, ContractNLI).

## Benchmarks y rendimiento

Resultados reportados por el autor, comparando la versión NVFP4 servida en vLLM 0.35.0 y SGLang 1.0.0 contra el modelo bf16 evaluado en transformers, sobre las mismas preguntas (40 OpenDecisions, 40 JevBench, 1.000 Typed Decisions):

| Benchmark | Acuerdo con bf16 (vLLM) | Acuerdo con bf16 (SGLang) | Precisión NVFP4 |
|---|---|---|---|
| OpenDecisions | 100 % | 100 % | no disponible |
| JevBench | 97,5 % | 97,5 % | no disponible |
| Typed Decisions | 91,1 % | 90,5 % | 0,731 (vLLM) / 0,734 (SGLang) |

La precisión del bf16 en Typed Decisions es 0,714. El autor señala que el bf16 servido por los mismos motores coincide solo en el 89,0 % (vLLM) y 89,8 % (SGLang) de las Typed Decisions, por lo que la mayor parte de la brecha proviene del prompt de decisión propio de los motores y no de la cuantización NVFP4.

## Requisitos de hardware

- VRAM estimada: ~20,5 GB de pesos en NVFP4; con KV cache en bf16 y 32.768 tokens de contexto, el consumo crece según el número de secuencias concurrentes (hasta 256 configuradas).
- GPU recomendadas: NVIDIA Blackwell, específicamente RTX PRO 6000 (usada en la validación) y familias B100/B200; NVFP4 requiere hardware Blackwell para aprovecharse plenamente.
- GPU consumer: no disponible de forma fiable; las RTX 40 (Ada) no soportan NVFP4 de forma nativa. Para consumer existe la variante GGUF del mismo autor.
- Despliegue: vLLM 0.35.0 (`--logprobs-mode raw_logprobs` obligatorio para el endpoint de decisión) y SGLang 1.0.0 (`--mem-fraction-static 0.85`, `--max-running-requests 256`). Para respuestas idénticas a la evaluación del modelo, usar transformers sobre el bf16 o llama.cpp/Ollama sobre la variante GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-31b-gemma4-NVFP4 (este) | 16,6 B | 32.768 | NVFP4 safetensors | muse-spark-open | Hugging Face |
| kroonen-ai/kai-decider-31b-gemma4 (base) | no disponible | no disponible | bf16 safetensors | muse-spark-open | Hugging Face |
| rob-x-ai/kai-decider-31b-gemma4-GGUF | no disponible | no disponible | GGUF | muse-spark-open | Hugging Face |

No se dispone de comparación con modelos de decisión de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo declara únicamente `en`, por lo que no es apto para castellano sin evaluación adicional.
- No es un modelo generativo: no produce texto libre, solo probabilidades sobre opciones definidas por el usuario.
- Dependencia del prompt: vLLM y SGLang generan su propio prompt de decisión desde la plantilla de chat, no desde `decision_template.jinja`; en aproximadamente 1 de cada 10 preguntas Typed Decisions la respuesta difiere de la del modelo, también en bf16.
- Requiere GPU Blackwell: NVFP4 no se aprovecha en arquitecturas anteriores; en otras GPU hay que recurrir al bf16 o al GGUF.
- Riesgo de alucinación en la estimación de probabilidades: el modelo puede asignar confianza alta a opciones incorrectas en estados ambiguos o fuera de distribución.
- Solapamiento de fuentes de entrenamiento con datasets públicos subyacentes a los benchmarks (ARC, BANKING77, CLINC150, CUAD, GoEmotions, etc.), aunque el autor descartó coincidencias exactas y casi duplicadas (45.385 filas eliminadas); los resultados en esos benchmarks pueden estar inflados.
- Licencia muse-spark-open: revisar el archivo `LICENSE-MUSE-SPARK-OPEN.md` antes de uso comercial; no es una licencia OSI estándar.
- Sin descargas ni likes en el momento de la ficha (0/0): ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-NVFP4
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4
- Variante GGUF: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Licencia: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-NVFP4/blob/main/LICENSE-MUSE-SPARK-OPEN.md
