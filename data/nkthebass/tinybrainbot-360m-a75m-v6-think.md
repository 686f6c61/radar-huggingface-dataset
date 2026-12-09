# nkthebass/tinybrainbot-360m-a75m-v6-think

## Resumen

TinyBrainBot-360M-A75M-v6-Think es un modelo de lenguaje de pequeno tamano (SLM) entrenado desde cero por el autor independiente nkthebass. Se trata de una rama del modelo base TinyBrainBot-360M-A75M-v6-Base, reentrenada al final del pipeline sobre problemas matematicos resueltos y posteriormente ajustada para tareas de pregunta-respuesta corta. El modelo emplea una arquitectura de mezcla de expertos (MoE) con 383 millones de parametros totales y aproximadamente 75 millones activos por token, y se carga como un `MixtralForCausalLM` estandar sin codigo personalizado.

La propuesta del modelo es un SLM que "muestra su trabajo": cuando la pregunta lo requiere, emite el razonamiento dentro de etiquetas think antes de dar la respuesta final, mientras que para preguntas factuales directas responde de forma concisa. Es relevante dentro del ecosistema de modelos diminutos porque combina entrenamiento desde cero con una ventana de contexto no especificada, licencia Apache 2.0 y pesos en safetensors y GGUF, lo que facilita su despliegue en hardware modesto.

El modelo esta disenado exclusivamente para ingles y se distribuye con un repositorio de 3,0 GB. Su interes practico radica en ser un banco de pruebas reproducible para investigacion en SLMs y en servir como componente ligero de pregunta-respuesta con razonamiento explicito en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), compatible con `MixtralForCausalLM` |
| Parametros totales | 383.429.376 (383M) |
| Parametros activos | Aproximadamente 75M por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye ficheros GGUF); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos entrenado desde cero, con 383M de parametros totales y unos 75M activos por token. La arquitectura es compatible con la clase `MixtralForCausalLM` de la libreria transformers, lo que implica un esquema de enrutamiento por token hacia un subconjunto de expertos, aunque el numero exacto de expertos, la dimension del modelo y la configuracion de atencion no se detallan en la informacion disponible.

El entrenamiento se realizo sobre una mezcla amplia de datasets publicos que incluye corpus web de alta calidad (DCLM-Ultra, DCLM-Ultra-1.1, FineWeb-Edu, FinePhrase, ClimbMix-400B), mezclas de investigacion (Dolmino-Mix-1124, Dolma3 Dolmino Pool, SmolLM-Corpus), datos enciclopedicos (Wikipedia, Cosmopedia), codigo (GitHub Code Clean), matematicas (OpenMathInstruct-2, UltraData-Math, FineMath, Orca-Math) y datos conversacionales y de QA (Gooaq, ELI5, FactBase-DCLM, YouTube filtrado). El numero total de tokens de entrenamiento no esta disponible. El proceso incluyo una fase final de reentrenamiento sobre problemas matematicos resueltos y un ajuste especifico de pregunta-respuesta con razonamiento en etiquetas think; no se menciona el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas factuales de forma concisa.
- Razonamiento explicito: emite el razonamiento dentro de etiquetas think cuando la pregunta lo requiere, y responde directamente cuando no.
- Resolucion de problemas matematicos verbales de varios pasos (sumas, restas, multiplicaciones encadenadas).
- Preguntas de conocimiento cientifico y de sentido comun en formato de eleccion multiple.
- Capacidad de respuesta en formato QA de un solo turno (single questions in, short answers out).
- No se documenta soporte de tool calling, function calling ni comportamiento agentico multi-paso.
- No se documenta soporte de vision, audio ni otras modalidades.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Banco de pruebas para investigacion en SLMs: el modelo sirve como referencia reproducible para estudiar el efecto de la mezcla de expertos y del ajuste con razonamiento explicito en modelos de menos de 400M de parametros, comparando directamente con la rama base publicada.
- Tutor de matematicas basicas: puede resolver problemas verbales de primaria mostrando los pasos intermedios en etiquetas think, lo que permite al usuario verificar el razonamiento y no solo la respuesta final.
- Clasificacion y respuesta de preguntas cientificas: con un 82,80 en SciQ y 66,58 en ARC-Easy, es adecuado para sistemas de quiz educativos o de refuerzo escolar en ingles que requieran respuestas cortas y verificables.
- Componente de QA en pipelines de bajo coste: al tener solo 75M de parametros activos y pesos GGUF, puede ejecutarse en CPU o GPU de gama de entrada dentro de un pipeline de preprocesado o filtrado de preguntas antes de derivar a un modelo mayor.
- Generacion de explicaciones paso a paso en documentacion tecnica: el modo con etiquetas think permite producir razonamientos encadenados para problemas aritmeticos o logicos simples en herramientas internas de validacion.
- Evaluacion comparativa de tecnicas de entrenamiento: al estar entrenado desde cero y publicar la rama base y la rama think, permite aislar el efecto del ajuste de razonamiento sobre benchmarks estandar (HellaSwag, ARC, PIQA, ArithMark).
- Demo educativa de arquitecturas MoE: su compatibilidad directa con `MixtralForCausalLM` facilita usarlo en cursos o talleres para ilustrar el enrutamiento de expertos con un modelo que cabe en hardware consumer.

## Benchmarks y rendimiento

Resultados zero-shot sobre conjuntos de test completos, metrica acc_norm (acc raw entre parentesis), declarados por el autor:

| Benchmark | TinyBrainBot-360M-A75M-v6-Think | TinyBrainBot-360M-A75M-v6-Base |
|---|--:|--:|
| HellaSwag | 43,81 (35,52) | 43,29 |
| ARC-Easy | 66,58 (70,24) | 62,67 |
| ARC-Challenge | 40,96 (38,14) | 37,97 |
| PIQA | 70,78 (70,13) | 72,03 |
| WinoGrande | 52,33 | 50,43 |
| OpenBookQA | 36,80 (24,80) | 38,20 |
| BoolQ | 50,43 | 46,82 |
| SciQ | 82,80 (87,00) | 79,30 |
| LAMBADA (OpenAI) | 35,32 | 34,72 |
| MMLU | 23,61 | 25,13 |
| CommonsenseQA | 21,29 | 20,80 |
| Social IQa | 40,12 | 39,20 |
| ArithMark-3 | 59,00 (58,70) | 44,70 |

Comparativa con modelos de tamano similar (datos del Open SLM Leaderboard):

| Modelo | Parametros | HellaSwag | ARC-E | ARC-C | PIQA |
|---|--:|--:|--:|--:|--:|
| TinyBrainBot-360M-A75M-v6-Think | 383M (75M activos) | 43,81 | 66,58 | 40,96 | 70,78 |
| SmolLM2-360M | 362M | 56,30 | 68,48 | 38,31 | 71,60 |
| LFM-2.5-350M-Base | 355M | 45,16 | 68,86 | 41,13 | 67,63 |
| MobileLLM-R1-360M-base | 359M | 44,20 | 61,32 | 34,56 | 68,44 |
| Boris-2-Think | 144M | 50,13 | 63,93 | 34,81 | 72,31 |
| KLM-1.6 | 99,0M | 45,28 | 61,07 | 33,53 | 70,18 |
| SmolLM2-135M | 135M | 43,22 | 58,63 | 29,69 | 68,44 |

Sondas de problemas verbales de cuatro opciones (azar = 25):

| Modelo | Respuestas erroneas | GSM8K | SVAMP | ASDiv | MultiArith |
|---|---|--:|--:|--:|--:|
| TinyBrainBot-360M-A75M-v6-Think | near | 47,0 (55,0) | 47,1 (49,1) | 61,8 (62,2) | 48,9 |
| TinyBrainBot-360M-A75M-v6-Base | near | 12,4 | 9,2 | 14,8 | no disponible |

## Requisitos de hardware

- VRAM estimada: con 383M de parametros totales, en float16 los pesos ocupan aproximadamente 0,77 GB; en cuantizacion de 4 bits, alrededor de 0,2 GB. El repositorio completo ocupa 3,0 GB, pero la inferencia solo necesita los pesos del modelo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060 o superior ejecuta el modelo en float16 sin problemas; en cuantizacion GGUF de 4 bits cabe incluso en GPUs integradas o en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y en CPU mediante llama.cpp u Ollama con los ficheros GGUF.
- Opciones de despliegue: transformers (carga como `MixtralForCausalLM`), llama.cpp, Ollama y TGI (el modelo incluye el tag `text-generation-inference` y `endpoints_compatible`). Tambien es compatible con vLLM al ser una arquitectura Mixtral estandar.
- Latencia y throughput: no disponibles. Por el reducido numero de parametros activos (75M), se espera una latencia muy baja en GPU y aceptable en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | HellaSwag | ARC-C | Disponibilidad |
|---|---|--:|---|---:|--:|---|
| TinyBrainBot-360M-A75M-v6-Think | 383M (75M activos) | no disponible | Apache 2.0 | 43,81 | 40,96 | Hugging Face, safetensors y GGUF |
| SmolLM2-360M | 362M | no disponible | Apache 2.0 | 56,30 | 38,31 | Hugging Face |
| LFM-2.5-350M-Base | 355M | no disponible | no disponible | 45,16 | 41,13 | Hugging Face |
| MobileLLM-R1-360M-base | 359M | no disponible | no disponible | 44,20 | 34,56 | Hugging Face |

TinyBrainBot destaca en ARC-Challenge frente a SmolLM2-360M y MobileLLM-R1-360M, pero queda por debajo de SmolLM2-360M en HellaSwag. En PIQA y ARC-Easy se situa en un rango intermedio. Su principal diferenciador es el modo de razonamiento explicito con etiquetas think y el hecho de estar entrenado desde cero con una mezcla de datos muy diversa.

## Limitaciones y advertencias

- Modelo de muy pequeno tamano: MMLU de 23,61 y CommonsenseQA de 21,29 indican un conocimiento del mundo y un razonamiento de sentido comun limitados; no es adecuado para tareas que requieran conocimiento factual amplio.
- Riesgo de alucinacion elevado: al ser un SLM entrenado desde cero, la generacion de hechos incorrectos es probable, especialmente fuera de los dominios de matematicas basicas y ciencia elemental.
- Solo ingles: no se documenta soporte de otros idiomas, por lo que su uso en castellano producira resultados deficientes.
- Longitud de contexto no especificada: se desconoce la ventana maxima, lo que dificulta planificar su uso en conversaciones multi-turno o documentos largos.
- Sin datos de conversacion en el ajuste think: el autor indica que el ajuste de razonamiento no incluye datos conversacionales, por lo que el modelo esta pensado para QA de un solo turno y no para dialogo.
- Sin soporte documentado de tool calling ni comportamiento agentico: no debe integrarse en pipelines que dependan de function calling sin validacion previa.
- Benchmarks declarados por el autor y no verificados: los resultados del model-index tienen `verified: false`, por lo que conviene tratarlos como indicativos.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo diminuto conviene evaluar su calidad en el dominio concreto antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-think
- Modelo base: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-base
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
