# rasyosef/LFM3-1.7B-DSpark

## Resumen

LFM3-1.7B-DSpark es un modelo borrador (draft model) para decodificación especulativa, no un modelo generativo autónomo. Lo desarrolla rasyosef sobre el modelo base LiquidAI/LFM3-1.7B y emplea la técnica DSpark, entrenada con la librería `speculators` del proyecto vLLM. Su función es acelerar la inferencia del modelo verificador LFM3-1.7B prediciendo varios tokens por paso, que luego se validan en paralelo, sin alterar la distribución de salida (aceleración sin pérdida de calidad).

El modelo tiene 316 millones de parámetros en bfloat16, un tamaño muy inferior a los 1.700 millones del verificador, y opera con un tamaño de bloque de 8 tokens especulativos. Según la model card, consigue hasta 3,14× de aceleración en matemáticas y 2,63× en código, con una media de 2,88× y una longitud media de aceptación de 2,83 tokens por paso de verificación.

Es relevante ahora porque la decodificación especulativa se ha consolidado como la vía práctica para reducir latencia en despliegues de producción sin reentrenar el modelo objetivo. Este borrador está pensado para integrarse en vLLM (requiere una build con el PR #66323) o en llama.cpp mediante el formato GGUF, y su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo borrador DSpark para decodificación especulativa (block size 8) sobre LFM3-1.7B |
| Parámetros totales | 316.395.009 (~0,3B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con muestras de 2.560 tokens, empaquetadas a 8.192) |
| Tipos de cuantización | bfloat16 (pesos nativos); build GGUF Q8_0 disponible en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en rasyosef/LFM3-1.7B-DSpark-GGUF |

## Arquitectura y entrenamiento

Se trata de un modelo borrador de decodificación especulativa entrenado con la técnica DSpark, implementada en la librería `speculators` del ecosistema vLLM (código de entrenamiento en el repositorio rasyosef/train-dspark-draft-models). El borrador utiliza estados ocultos auxiliares extraídos de las capas 3, 11, 19 y 23 del verificador LFM3-1.7B, y dispone de un vocabulario propio de borrador de 32.000 tokens. Trabaja en bfloat16 con un tamaño de bloque de 8 tokens especulativos.

El entrenamiento se realizó sobre 100.000 prompts filtrados del dataset mlabonne/open-perfectblend, con respuestas generadas por el propio verificador, longitud de muestra de 2.560 tokens y empaquetado a 8.192. Se ejecutaron 4 épocas con learning rate 4e-4, scheduler coseno con 4% de warmup y partición train/val 98/2. La función de pérdida combina cross-entropy y total variation con pesos `{"ce": 0.1, "tv": 0.9}`. No se menciona RLHF ni DPO.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa sin pérdida de calidad (lossless): el verificador valida los tokens propuestos en paralelo.
- Predicción multi-token por paso con tamaño de bloque de 8 y hasta 9 tokens comprometidos por verificación (incluido el token bonus).
- Mayor eficacia en dominios estructurados: aceptación media de 4,10 en matemáticas y 3,24 en HumanEval.
- Funciona en tareas de RAG (2,97), tool calling (2,68), traducción (2,63), escritura (2,59), preguntas (2,57), resumen (2,47) y QA (2,45) según las longitudes de aceptación publicadas.
- Integración con vLLM mediante `--speculative-config` y con llama.cpp mediante `--spec-type draft-dspark`.
- No genera respuestas de forma autónoma: solo propone tokens para el verificador LFM3-1.7B.
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada.

## Casos de uso

- Servicio de chat de baja latencia: desplegar LFM3-1.7B con este borrador en vLLM reduce el tiempo hasta el primer token y el throughput por usuario, adecuado para asistentes conversacionales con carga interactiva.
- Generación de código en producción: con 2,63× de aceleración en HumanEval, encaja en pipelines de autocompletado o revisión de código donde la latencia por petición es crítica.
- Razonamiento matemático y tutoría: la aceleración de 3,14× en math_reasoning lo hace idóneo para aplicaciones que resuelven problemas paso a paso con muchos tokens de salida.
- RAG sobre documentación: con aceptación de 2,97 en el subset rag, mejora la velocidad de respuestas aumentadas con recuperación en bases de conocimiento.
- Agentes con tool calling: aceptación de 2,68 en tool_call permite flujos multi-paso con llamadas a funciones sin penalizar en exceso la latencia.
- Traducción y resumen por lotes: útil en pipelines de procesamiento masivo de texto donde el coste por token domina y se busca maximizar tokens por segundo.
- Despliegue en hardware limitado: al ser un borrador de ~0,3B en bfloat16, el coste adicional de memoria frente al verificador es reducido, lo que permite activarlo en GPUs de una sola tarjeta.

## Benchmarks y rendimiento

Evaluación sobre RedHatAI/speculator_benchmarks con parámetros de generación por defecto (temperature 0.1, top_k 50, repetition_penalty 1.1), una A100 40GB y concurrencia 1. Baseline: LFM3-1.7B sin decodificación especulativa.

| Subset | Baseline (tok/s) | DSpark (tok/s) | Aceleración |
|---|---|---|---|
| math_reasoning | 220,8 | 692,9 | 3,14× |
| HumanEval | 221,0 | 580,2 | 2,63× |
| Media | 220,9 | 636,6 | 2,88× |

Longitud de aceptación por subset (block size 8, máximo 9,0):

| Subset | acceptance_length |
|---|---|
| math_reasoning | 4,101 |
| HumanEval | 3,243 |
| rag | 2,971 |
| tool_call | 2,684 |
| translation | 2,630 |
| writing | 2,586 |
| question | 2,573 |
| summarization | 2,467 |
| qa | 2,446 |
| Ponderada global | 2,832 (485.518 pasos de verificación) |

## Requisitos de hardware

- VRAM estimada: el borrador ocupa ~0,6 GB en bfloat16 (316M parámetros), adicionales a la memoria del verificador LFM3-1.7B (~3,4 GB en bf16).
- GPU recomendadas: los benchmarks se midieron en una A100 40GB; por tamaño, cabe holgadamente en GPUs consumer como RTX 4090, RTX 3090 o RTX 4080 junto con el verificador en bf16.
- Cabe en GPU consumer: sí, el conjunto verificador + borrador en bf16 ocupa del orden de 4 GB, por lo que es viable en tarjetas de 8 GB o más.
- Opciones de despliegue: vLLM (requiere build nightly con el PR #66323) y llama.cpp con GGUF Q8_0 del borrador y del verificador.
- Latencia y throughput: 636,6 tok/s de media en A100 40GB con concurrencia 1; no se han publicado mediciones en otras GPUs ni con carga concurrente.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Aceleración | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-1.7B-DSpark | Borrador especulativo para LFM3-1.7B | ~0,3B | no disponible | 2,88× media (medido) | Apache 2.0 | HF (safetensors y GGUF) |
| LFM3-1.7B (base) | Modelo generativo verificador | 1,7B | no disponible | 1× (referencia) | no disponible | HF |
| Borradores EAGLE/Medusa genéricos | Borradores especulativos | variable | no disponible | variable | variable | variable |

No se dispone de datos de otros borradores específicos para LFM3-1.7B en la información proporcionada; la comparación con alternativas genéricas queda como no disponible en cifras concretas.

## Limitaciones y advertencias

- Solo funciona con LFM3-1.7B como verificador; no es reutilizable con otros modelos.
- El throughput solo se midió en math_reasoning y HumanEval; el resto de subsets solo aporta datos de aceptación.
- No se evaluó con temperature 0, carga concurrente ni contextos superiores a las muestras de entrenamiento de 2.560 tokens.
- Requiere una build de vLLM con el PR #66323, aún no incluida en una release estable; en producción implica usar nightly.
- Al ser un modelo borrador, no debe usarse como generador autónomo: su salida depende de la validación del verificador.
- Sesgos y riesgos de alucinación: heredados del verificador y del dataset open-perfectblend; no se documentan análisis específicos.
- Idiomas soportados: no disponibles de forma explícita; el rendimiento multilingüe no está medido.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base LFM3-1.7B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasyosef/LFM3-1.7B-DSpark
- Build GGUF del borrador: https://huggingface.co/rasyosef/LFM3-1.7B-DSpark-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Librería speculators: https://github.com/vllm-project/speculators
- Código de entrenamiento: https://github.com/rasyosef/train-dspark-draft-models
- PR de vLLM #66323: https://github.com/vllm-project/vllm/pull/66323
- Dataset de evaluación: https://huggingface.co/datasets/RedHatAI/speculator_benchmarks
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
