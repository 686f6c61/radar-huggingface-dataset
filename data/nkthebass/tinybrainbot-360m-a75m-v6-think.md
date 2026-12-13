# nkthebass/tinybrainbot-360m-a75m-v6-think

## Resumen

TinyBrainBot-360M-A75M-v6-Think es un modelo de lenguaje de tipo mixture of experts (MoE) entrenado desde cero por el desarrollador independiente nkthebass. Con 383 millones de parámetros totales y aproximadamente 75 millones activos por token, está diseñado específicamente para responder preguntas cortas y resolver problemas de palabras (word problems) mostrando el razonamiento en un bloque de etiquetas think cuando la pregunta lo requiere. Se carga como un `MixtralForCausalLM` estándar sin código personalizado y se distribuye también en formato GGUF.

El modelo es una rama del entrenamiento TinyBrainBot-360M-A75M-v6-Base, reentrenada al final con problemas de palabras resueltos y ajustada posteriormente para question answering: entra una pregunta, sale una respuesta corta, con el razonamiento explícito cuando hace falta. Su relevancia radica en que demuestra que un modelo de menos de 400M de parámetros puede obtener resultados competitivos en tareas de razonamiento aritmético elemental frente a alternativas del mismo rango, con una licencia Apache 2.0 permisiva para uso comercial.

La arquitectura es un transformer MoE con atención estándar, sin innovaciones de decodificación especulativa ni atención lineal. El contexto máximo no está especificado en la información disponible. El modelo está entrenado exclusivamente en inglés y su ventana de aplicación práctica es el razonamiento de sentido común y la aritmética de una sola etapa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mixture of experts (MoE), compatible con `MixtralForCausalLM` |
| Parámetros totales | 383.429.376 (383M) |
| Parámetros activos | ~75M por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF disponible (variantes no especificadas); safetensors en float32/float16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con capas de mixture of experts, implementada de forma que es compatible con la clase `MixtralForCausalLM` de la librería Transformers sin necesidad de código personalizado. Esto implica un enrutador que selecciona un subconjunto de expertos por token, activando aproximadamente 75M de los 383M parámetros totales en cada paso. No se especifica el número de expertos, el número de expertos activos por token ni la dimensión oculta en la información disponible.

El entrenamiento se realizó desde cero sobre una mezcla extensa de datasets que incluye corpus web de alta calidad (DCLM-Ultra, fineweb-edu, finephrase), datos educativos y de razonamiento (cosmopedia, OpenMathInstruct-2, finemath, orca-math-word-problems), código (github-code-clean), matemáticas (UltraData-Math), Wikipedia, YouTube filtrado y datasets de question answering (gooaq, eli5). No se especifica el número total de tokens de entrenamiento. El proceso incluyó una fase final de reentrenamiento con problemas de palabras resueltos y un ajuste específico de question answering con etiquetas think. No se menciona el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y question answering de una sola pregunta con respuesta corta.
- Razonamiento aritmético de una etapa con desglose explícito en etiquetas think (por ejemplo, multiplicación seguida de resta).
- Razonamiento de sentido común y respuesta a preguntas de ciencia elemental (ARC, SciQ, OpenBookQA).
- Resolución de problemas de palabras (word problems) con formato de respuesta numérica.
- Capacidad de mostrar u omitir el razonamiento según la complejidad de la pregunta.
- No se menciona soporte de tool calling ni function calling en la información disponible.
- No se menciona soporte de agentes ni razonamiento multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés.
- No se menciona soporte de visión ni audio.

## Casos de uso

- **Asistente educativo de aritmética elemental**: el modelo puede resolver problemas de palabras de una o dos operaciones mostrando el desglose paso a paso en etiquetas think, lo que lo hace adecuado para tutoría de matemáticas de primaria y secundaria básica.
- **Sistema de question answering sobre FAQ**: con preguntas cortas y respuestas concisas, encaja en pipelines de atención al cliente donde la consulta es directa y la respuesta esperada es breve, sin necesidad de conversaciones multi-turno largas.
- **Generación de explicaciones razonadas en aplicaciones de estudio**: el bloque de razonamiento permite generar explicaciones intermedias que el usuario puede leer, útil en aplicaciones de aprendizaje donde se valora el "cómo se llega" a la respuesta.
- **Filtrado y clasificación de respuestas numéricas**: su capacidad de responder con un número tras "The answer is" lo hace útil como componente de verificación en pipelines que necesitan extraer resultados numéricos de problemas planteados en texto.
- **Prototipado rápido en entornos con recursos limitados**: al requerir poca VRAM y caber en GPU de consumo, sirve para experimentar con arquitecturas MoE y pipelines de razonamiento sin infraestructura dedicada.
- **Evaluación comparativa de modelos pequeños**: útil como baseline en investigación sobre modelos de menos de 500M de parámetros, especialmente en tareas de aritmética y sentido común, dado que el autor publica comparativas detalladas.
- **Generación de respuestas de ciencia en aplicaciones de trivia**: su rendimiento en SciQ (82,6 acc_norm) lo hace viable para responder preguntas de ciencia de nivel básico en aplicaciones de quiz o divulgación.

## Benchmarks y rendimiento

Resultados declarados por el autor, zero-shot, conjuntos de test completos, acc_norm (raw acc entre paréntesis cuando está disponible):

| Benchmark | TinyBrainBot-360M-A75M-v6-Think | TinyBrainBot-360M-A75M-v6-Base |
|---|--:|--:|
| HellaSwag | 43,93 (35,51) | 43,29 |
| ARC-Easy | 66,79 (70,41) | 62,67 |
| ARC-Challenge | 41,04 (38,14) | 37,97 |
| PIQA | 70,78 (70,02) | 72,03 |
| WinoGrande | 52,33 | 50,43 |
| OpenBookQA | 36,80 (24,80) | 38,20 |
| BoolQ | 50,34 | 46,82 |
| SciQ | 82,60 (87,00) | 79,30 |
| LAMBADA (OpenAI) | 35,38 | 34,72 |
| MMLU | 23,60 | 25,13 |
| CommonsenseQA | 21,29 | 20,80 |
| Social IQa | 40,12 | 39,20 |
| ArithMark-3 | 59,00 (58,70) | 44,70 |

Comparativa con modelos similares (datos del autor, procedentes del Open SLM Leaderboard):

| Modelo | Parámetros | HellaSwag | ARC-E | ARC-C | PIQA |
|---|--:|--:|--:|--:|--:|
| TinyBrainBot-360M-A75M-v6-Think | 383M (75M activos) | 43,93 | 66,79 | 41,04 | 70,78 |
| TinyBrainBot-360M-A75M-v6-Base | 383M (75M activos) | 43,29 | 62,67 | 37,97 | 72,03 |
| SmolLM2-360M | 362M | 56,30 | 68,48 | 38,31 | 71,60 |
| LFM-2.5-350M-Base | 355M | 45,16 | 68,86 | 41,13 | 67,63 |
| MobileLLM-R1-360M-base | 359M | 44,20 | 61,32 | 34,56 | 68,44 |
| Boris-2-Think | 144M | 50,13 | 63,93 | 34,81 | 72,31 |
| KLM-1.6 | 99,0M | 45,28 | 61,07 | 33,53 | 70,18 |
| SmolLM2-135M | 135M | 43,22 | 58,63 | 29,69 | 68,44 |

Problemas de palabras (four-choice probes, 500 GSM8K, 293 SVAMP, 400 ASDiv, 180 MultiArith):

| Modelo | Tipo de distractores | GSM8K | SVAMP | ASDiv | MultiArith |
|---|---|--:|--:|--:|--:|
| TinyBrainBot-360M-A75M-v6-Think | near | 47,0 (55,0) | 47,1 (49,1) | 61,8 (62,2) | 48,9 (48,9) |
| TinyBrainBot-360M-A75M-v6-Think | trap | 23,0 (17,8) | 32,1 (30,4) | 39,2 (38,8) | 27,8 (28,3) |

## Requisitos de hardware

- VRAM estimada para inferencia: con 383M parámetros, en float16 requiere aproximadamente 0,8 GB; en cuantización de 8 bits, unos 0,4 GB; en 4 bits, unos 0,2 GB. El repo ocupa 3,0 GB, lo que incluye múltiples formatos de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060 o superior pueden ejecutar el modelo con holgura. Para despliegue en servidor, una T4 o A10 es más que suficiente; A100 o H100 no son necesarias.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 2 GB de VRAM, incluidas GTX 1650, RTX 3050 y similares. También puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: transformers (carga como `MixtralForCausalLM`), llama.cpp y Ollama mediante los archivos GGUF, text-generation-inference (el modelo tiene tag `text-generation-inference` y `endpoints_compatible`). vLLM no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el reducido número de parámetros activos (75M), la latencia debería ser baja en hardware consumer, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag | ARC-C | Licencia | Disponibilidad |
|---|---|--:|--:|--:|---|---|
| TinyBrainBot-360M-A75M-v6-Think | 383M (75M activos) | no disponible | 43,93 | 41,04 | Apache 2.0 | Hugging Face, GGUF |
| SmolLM2-360M | 362M | no disponible en la ficha | 56,30 | 38,31 | Apache 2.0 | Hugging Face |
| LFM-2.5-350M-Base | 355M | no disponible en la ficha | 45,16 | 41,13 | no disponible en la ficha | Hugging Face |
| MobileLLM-R1-360M-base | 359M | no disponible en la ficha | 44,20 | 34,56 | no disponible en la ficha | Hugging Face |

El modelo destaca en ARC-Challenge (41,04) frente a SmolLM2-360M (38,31) y MobileLLM-R1-360M (34,56), y queda ligeramente por debajo de LFM-2.5-350M (41,13). En HellaSwag es claramente inferior a SmolLM2-360M (43,93 frente a 56,30). En PIQA se sitúa en la media del grupo. La principal ventaja diferencial es el razonamiento aritmético explícito con etiquetas think y la licencia Apache 2.0.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no soporta castellano ni otros idiomas de forma fiable.
- Riesgo elevado de alucinación en preguntas de conocimiento general: MMLU de 23,60 y CommonsenseQA de 21,29 indican un conocimiento factual muy limitado.
- El contexto máximo no está documentado; no se recomienda su uso en tareas que requieran ventanas largas.
- Rendimiento bajo en tareas de sentido común conversacional (HellaSwag 43,93) y en razonamiento de múltiples pasos.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- El ajuste think no incluye datos de conversación, por lo que no está pensado para diálogo multi-turno.
- En problemas de palabras con distractores trampa (trap), el rendimiento cae notablemente (GSM8K trap: 23,0 frente a near: 47,0), lo que indica fragilidad ante opciones que incluyen números del enunciado o resultados de un solo paso.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con un tamaño que limita su fiabilidad en producción para tareas críticas.
- No se especifican sesgos conocidos en la información disponible, aunque al entrenarse sobre corpus web es probable que herede sesgos de esos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-think
- Modelo base: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-base
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
