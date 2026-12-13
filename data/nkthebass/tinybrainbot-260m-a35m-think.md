# nkthebass/tinybrainbot-260m-a35m-think

## Resumen

TinyBrainBot-260M-A35M-Think es un modelo de lenguaje de tipo mixture of experts (MoE) entrenado desde cero por el desarrollador independiente nkthebass. Con 279 millones de parámetros totales y aproximadamente 36 millones activos por token, se presenta como una versión afinada para respuesta a preguntas de su modelo base TinyBrainBot-260M-A35M-Base. Su particularidad es que expone el razonamiento en un bloque delimitado por etiquetas think antes de dar la respuesta final, lo que permite inspeccionar el proceso de resolución en tareas aritméticas y de sentido común.

El modelo se carga como un `MixtralForCausalLM` estándar de la librería transformers, sin código personalizado, y se distribuye tanto en safetensors como en formato GGUF, lo que facilita su despliegue en entornos con recursos limitados. Está entrenado exclusivamente en inglés y se orienta a preguntas individuales con respuestas cortas, no a conversaciones multi-turno.

Su relevancia radica en ser un ejemplo de modelo pequeño entrenado íntegramente desde cero con datos públicos diversos (DCLM, FineWeb-Edu, Dolmino, SmolLM-corpus, Cosmopedia, Wikipedia, código de GitHub, datasets matemáticos como OpenMathInstruct-2 y Finemath, entre otros), y en demostrar que un MoE de menos de 300 millones de parámetros puede superar ligeramente a su base en varias pruebas de razonamiento y matemáticas elementales. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) tipo Mixtral, transformer decoder |
| Parámetros totales | 279.286.272 (según safetensors) |
| Parámetros activos | ~36M por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (disponible en el repo); otras cuantizaciones no especificadas |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos al estilo Mixtral, con 279M de parámetros totales y unos 36M activos por token. Se entrenó desde cero sobre una mezcla amplia de datasets públicos que incluye corpus web filtrados (DCLM-Ultra, FineWeb-Edu, Finephrase), datos educativos y de razonamiento (Cosmopedia, Dolmino, SmolLM-corpus), Wikipedia, código de GitHub, y varios conjuntos matemáticos (OpenMathInstruct-2, UltraData-Math, Finemath, Orca-Math). El modelo base se afinó posteriormente para respuesta a preguntas con un tune específico que, según el autor, no incluye datos de conversación.

La innovación destacable es el modo de razonamiento explícito: el modelo genera un bloque delimitado por etiquetas think con los pasos intermedios cuando la pregunta lo requiere, y a continuación la respuesta final. El ajuste se evaluó comparando contra el modelo base, con mejoras en HellaSwag (+0,6), ARC-Easy (+1,7), ARC-Challenge (+0,3), PIQA (+0,4) y en pruebas de problemas verbales de cuatro opciones (GSM8K de 19,4 a 24,4; SVAMP de 18,4 a 27,3; ASDiv de 24,8 a 35,8). No se detalla el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y respuesta a preguntas de un solo turno, con respuestas cortas.
- Razonamiento explícito mediante etiquetas think en preguntas que requieren varios pasos (aritmética, problemas verbales).
- Razonamiento matemático elemental: problemas de palabras de cuatro opciones (GSM8K, SVAMP, ASDiv, MultiArith) y aritmética (ArithMark-3.0).
- Conocimiento de sentido común y ciencia básica (HellaSwag, PIQA, ARC, OpenBookQA, SciQ).
- Comprensión lectora y respuesta booleana (BoolQ, LAMBADA).
- Capacidad multilingüe: no disponible (solo inglés).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Respuesta a preguntas educativas de ciencia y sentido común: el modelo puede responder preguntas de opción múltiple o abiertas sobre conceptos básicos (ARC, OpenBookQA, SciQ), útil en plataformas de aprendizaje o tutores automáticos de nivel escolar.
- Resolución de problemas aritméticos verbales: gracias a su modo de razonamiento con etiquetas think, puede desglosar problemas de palabras sencillos (por ejemplo, "María lee 12 páginas al día...") y mostrar los pasos intermedios, lo que facilita la verificación por parte del usuario.
- Clasificación y respuesta booleana en textos: su rendimiento en BoolQ (54,56 de acc_norm) permite usarlo en tareas de verificación de afirmaciones contra un contexto breve, como filtros de preguntas frecuentes.
- Evaluación comparativa de modelos pequeños: sirve como referencia ligera para investigar el comportamiento de MoE de bajo parámetro y el razonamiento explícito en entornos con pocos recursos.
- Despliegue en dispositivos con recursos limitados: al tener 279M de parámetros totales y ~36M activos, y estar disponible en GGUF, puede ejecutarse en CPU o GPU de gama baja para prototipos de generación de texto en inglés.
- Generación de explicaciones paso a paso en herramientas de estudio: el bloque de razonamiento permite construir interfaces que muestran el "cómo se resuelve" además del resultado, adecuado para cuadernos de ejercicios o asistentes de matemáticas básicas.
- Filtrado y preprocesamiento de datos en inglés: puede emplearse para tareas de etiquetado simple o generación de respuestas cortas en pipelines de datos, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot, conjuntos de test completos, acc_norm; entre paréntesis la precisión bruta cuando se indica):

| Modelo | Parámetros | HellaSwag | ARC-E | ARC-C | PIQA |
|---|---:|---:|---:|---:|---:|
| **TinyBrainBot-260M-A35M-Think** | 279M (36M activos) | **39,84** | **64,98** | **39,08** | **70,08** |
| *(precisión bruta)* | | *33,72* | *69,32* | *36,52* | *69,10* |
| TinyBrainBot-260M-A35M-Base | 279M (36M activos) | 39,25 | 63,26 | 38,82 | 69,64 |
| TinyBrainBot-360M-A75M-v6-Base | 383M (75M activos) | 43,29 | 62,67 | 37,97 | 72,03 |
| SmolLM2-360M | 362M | 56,30 | 68,48 | 38,31 | 71,60 |
| LFM-2.5-350M-Base | 355M | 45,16 | 68,86 | 41,13 | 67,63 |
| MobileLLM-R1-360M-base | 359M | 44,20 | 61,32 | 34,56 | 68,44 |
| Boris-2-Think | 144M | 50,13 | 63,93 | 34,81 | 72,31 |
| KLM-1.6 | 99,0M | 45,28 | 61,07 | 33,53 | 70,18 |
| SmolLM2-135M | 135M | 43,22 | 58,63 | 29,69 | 68,44 |

Suite ampliada (zero-shot, conjuntos completos, lm-eval, float32):

| Benchmark | acc_norm (o acc) | Precisión bruta | TinyBrainBot-260M-A35M-Base |
|---|---:|---:|---:|
| HellaSwag | 39,84 | 33,72 | 39,25 |
| ARC-Easy | 64,98 | 69,32 | 63,26 |
| ARC-Challenge | 39,08 | 36,52 | 38,82 |
| PIQA | 70,08 | 69,10 | 69,64 |
| WinoGrande | 51,54 | — | 52,25 |
| OpenBookQA | 36,60 | 23,60 | 35,20 |
| BoolQ | 54,56 | — | 49,14 |
| SciQ | 79,40 | 85,00 | 79,40 |
| LAMBADA (OpenAI) | 33,48 | — | 32,82 |
| MMLU | 24,86 | — | 24,65 |
| CommonsenseQA | 22,60 | — | 22,03 |
| Social IQa | 39,87 | — | 40,12 |
| ArithMark-3 | 47,20 | 47,10 | 45,20 |

Problemas verbales de cuatro opciones (azar = 25):

| Modelo | Respuestas incorrectas | GSM8K | SVAMP | ASDiv | MultiArith |
|---|---|---:|---:|---:|---:|
| **TinyBrainBot-260M-A35M-Think** | near | 47,8 | 35,5 | 55,5 | 37,2 |
| *(precisión bruta)* | | *54,4* | *36,9* | *54,8* | *37,2* |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 279M de parámetros, en float16 requiere aproximadamente 0,56 GB solo para pesos; con overhead de activaciones y caché, cabe holgadamente en menos de 2 GB. En cuantización GGUF de 4 bits, el peso ronda los 150-200 MB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.). Para mayor throughput, una RTX 4090 o A100 no son necesarias pero aceleran la inferencia.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas, e incluso en CPU.
- Opciones de despliegue: transformers (carga como `MixtralForCausalLM`), llama.cpp/Ollama mediante los archivos GGUF, y text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag | ARC-E | ARC-C | PIQA | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---:|---|---|
| **TinyBrainBot-260M-A35M-Think** | 279M (36M activos) | no disponible | 39,84 | 64,98 | 39,08 | 70,08 | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| SmolLM2-360M | 362M | no disponible | 56,30 | 68,48 | 38,31 | 71,60 | Apache 2.0 | Hugging Face |
| LFM-2.5-350M-Base | 355M | no disponible | 45,16 | 68,86 | 41,13 | 67,63 | no disponible | Hugging Face |
| MobileLLM-R1-360M-base | 359M | no disponible | 44,20 | 61,32 | 34,56 | 68,44 | no disponible | Hugging Face |

SmolLM2-360M supera claramente al modelo en HellaSwag y ARC-E, mientras que TinyBrainBot-260M-A35M-Think queda por delante en PIQA frente a LFM-2.5-350M-Base y MobileLLM-R1-360M-base, y en ARC-E frente a MobileLLM. La ventaja principal del modelo es su bajo número de parámetros activos (36M) y su licencia Apache 2.0, que facilita el uso comercial.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no soporta otros idiomas de forma fiable.
- Orientado a preguntas individuales y respuestas cortas; no está diseñado para conversaciones multi-turno (el autor indica que el tune no incluye datos de conversación).
- Riesgo de alucinación inherente a modelos pequeños; sus resultados en MMLU (24,86) y CommonsenseQA (22,60) son bajos y limitan su uso en tareas de conocimiento amplio.
- Rendimiento inferior a modelos de tamaño similar como SmolLM2-360M en HellaSwag (39,84 frente a 56,30), lo que sugiere menor capacidad de sentido común.
- El bloque de razonamiento con etiquetas think puede alargar las respuestas y aumentar la latencia en comparación con respuestas directas.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar su uso en documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye "tal cual" sin garantías; el autor no ofrece soporte ni mantenimiento.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-260m-a35m-think
- Modelo base: https://huggingface.co/nkthebass/tinybrainbot-260m-a35m-base
- Open SLM Leaderboard (referencia de comparativas): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
