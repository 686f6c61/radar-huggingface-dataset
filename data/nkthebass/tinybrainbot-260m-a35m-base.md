# nkthebass/tinybrainbot-260m-a35m-base

## Resumen

TinyBrainBot-260M-A35M-Base es un modelo de lenguaje de tipo mixture-of-experts (MoE) entrenado desde cero por el desarrollador independiente nkthebass. Con 279,3 millones de parametros totales y aproximadamente 36,4 millones activos por token fuera del embedding, emplea 36 expertos SwiGLU por capa con enrutamiento top-4, y se carga como un `MixtralForCausalLM` estandar sin codigo personalizado. Su ventana de contexto es de 2.048 tokens.

El modelo se entrena sobre 22,5 mil millones de tokens: 22,3 mil millones de preentrenamiento desde cero y un ajuste posterior de 0,23 mil millones de tokens centrado en ciencia sobre la mitad de los expertos. Es el primer modelo de la familia TinyBrainBot entrenado sin ejercicios aritmeticos sinteticos: sus matematicas provienen de problemas verbales resueltos en ingles llano. Segun el autor, no se emplearon datos de entrenamiento ni de test de los benchmarks evaluados.

Su relevancia radica en explorar una forma mas pequena que la de TinyBrainBot-360M-A75M-v6-Base (la mitad de parametros activos) manteniendo o superando sus resultados en ARC-Easy y ARC-Challenge. Es un modelo base, no un modelo de chat, distribuido bajo licencia Apache 2.0 y con pesos en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mixture-of-experts (MoE), compatible con `MixtralForCausalLM` |
| Parametros totales | 279.286.272 (279,3 M); 262,9 M fuera del embedding |
| Parametros activos | 36,4 M por token fuera del embedding de 16,4 M (embedding atado) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF F16, Q8_0 y Q4_K_M (ademas de pesos safetensors en precision completa) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atencion de grupo (GQA) de 8 cabezas de consulta de 64 dimensiones y 2 cabezas KV, normalizacion RMSNorm y embeddings rotatorios (RoPE). La dimension oculta es 512 y consta de 12 capas. Cada capa incorpora 36 expertos SwiGLU de anchura 384 con enrutamiento top-4 mediante un router lineal por capa. El vocabulario es de 32.000 tokens SentencePiece, con un token propio para el salto de linea y un token de indentacion por cada secuencia de cuatro espacios. El embedding esta atado y suma 16,4 M de parametros.

El entrenamiento comprende 22,3 mil millones de tokens de preentrenamiento desde cero con una tasa de aprendizaje de 1e-3 tras 2.000 pasos de calentamiento, mantenida durante el grueso del entrenamiento y una fase corta con abundancia de transcripciones de lengua hablada, para decaer despues hasta cero. Le sigue un ajuste de 0,23 mil millones de tokens centrado en ciencia aplicado a la mitad de los expertos. El corpus combina fuentes como DCLM-Ultra, climbmix-400b-shuffle, fineweb-edu, dolmino-mix-1124, smollm-corpus, cosmopedia, Wikipedia, GitHub Code Clean, Gooaq, ELI5, FinePhrase, OpenMathInstruct-2, UltraData-Math, finemath y orca-math-word-problems-200k, entre otras.

## Capacidades

- Generacion de texto en ingles mediante continuacion de prompt (modelo base, sin formato de chat).
- Razonamiento de sentido comun y respuesta a preguntas de opcion multiple (ARC, HellaSwag, PIQA, OpenBookQA, SciQ).
- Aritmetica basica y problemas verbales de matematicas, entrenada sin ejercicios sinteticos.
- Generacion y continuacion de codigo, dado el corpus de GitHub Code Clean incluido en el entrenamiento.
- Cobertura de conocimiento general y cientifico por la mezcla de datos de ciencia y enciclopedicos.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Multilingue: no disponible; solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado e investigacion de arquitecturas MoE: su forma compacta (36 expertos, top-4, 512 de oculto) permite experimentar con enrutamiento y eficiencia de parametros activos en hardware modesto.
- Completado de texto y autocompletado en ingles: al ser un modelo base, encaja en tareas de continuacion de frases, parrafos o documentacion tecnica con prompts de una sola pasada.
- Educacion y tutoria basica de ciencia: su ajuste centrado en ciencia y sus resultados en SciQ y ARC lo hacen util para generar explicaciones y preguntas de nivel escolar.
- Generacion de problemas verbales de matematicas: el entrenamiento con word problems en ingles llano permite producir enunciados aritmeticos sencillos para material didactico.
- Experimentos de bajo coste en entornos con recursos limitados: sus versiones GGUF Q4_K_M (190 MB) y Q8_0 (298 MB) caben en CPU y en GPU de gama baja para pruebas de inferencia local.
- Evaluacion comparativa de modelos pequenos: sirve como referencia en pipelines de evaluacion tipo Open SLM Leaderboard para medir el efecto del tamano y del enrutamiento MoE.
- Filtrado y clasificacion ligera de texto en ingles: la continuacion condicionada permite construir clasificadores de pocos ejemplos en tareas de texto corto.

## Benchmarks y rendimiento

Resultados declarados por el autor, zero-shot sobre conjuntos de test completos, metrica acc_norm (accuracy bruta entre parentesis cuando se dispone de ella):

| Benchmark | acc_norm | acc bruta |
|---|---:|---:|
| HellaSwag | 39,19 | 33,57 |
| ARC-Easy | 63,22 | 69,11 |
| ARC-Challenge | 38,74 | 35,24 |
| PIQA | 69,64 | 69,64 |
| WinoGrande | 52,25 | no disponible |
| OpenBookQA | 35,20 | 24,20 |
| BoolQ | 49,14 | no disponible |
| SciQ | 79,40 | 83,50 |
| LAMBADA (OpenAI) | 32,82 | no disponible |
| MMLU | 24,65 | no disponible |
| CommonsenseQA | 22,03 | no disponible |
| Social IQa | 40,12 | no disponible |
| ArithMark-3 | 45,20 | 45,60 |

En 1.380 problemas aritmeticos reservados, con habilidades y enunciados no vistos, el autor reporta una puntuacion de 53,8. Comparativa con modelos de tamano similar segun la model card (cifras de otros modelos tomadas del Open SLM Leaderboard):

| Modelo | Parametros | HellaSwag | ARC-E | ARC-C | PIQA |
|---|---:|---:|---:|---:|---:|
| TinyBrainBot-260M-A35M-Base | 279 M (36 M activos) | 39,19 | 63,22 | 38,74 | 69,64 |
| TinyBrainBot-360M-A75M-v6-Base | 383 M (75 M activos) | 43,29 | 62,67 | 37,97 | 72,03 |
| SmolLM2-360M | 362 M | 56,30 | 68,48 | 38,31 | 71,60 |
| LFM-2.5-350M-Base | 355 M | 45,16 | 68,86 | 41,13 | 67,63 |
| MobileLLM-R1-360M-base | 359 M | 44,20 | 61,32 | 34,56 | 68,44 |
| SmolLM2-135M | 135 M | 43,22 | 58,63 | 29,69 | 68,44 |

## Requisitos de hardware

- VRAM estimada: en F16 los pesos ocupan aproximadamente 560 MB; en Q8_0 unos 298 MB; en Q4_K_M unos 190 MB. Con la cache KV de contexto 2.048 y overhead de runtime, la inferencia cabe holgadamente en menos de 1 GB en cuantizacion baja.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre (por ejemplo, GTX 1650, RTX 3050, RTX 4060) es suficiente; en A100 o H100 el modelo queda limitado por latencia, no por memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (con `AutoModelForCausalLM`), llama.cpp, LM Studio, Ollama y Jan mediante los ficheros GGUF; tambien es compatible con text-generation-inference y endpoints segun los tags del repositorio.
- Latencia y throughput: no disponible.
- Nota de uso en GGUF: para que la salida greedy coincida con transformers, el prompt debe empezar con un espacio (`-p " The water cycle ..."`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | ARC-C | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| TinyBrainBot-260M-A35M-Base | 279 M (36 M activos) | 2.048 | 39,19 | 38,74 | Apache 2.0 | Hugging Face, GGUF |
| TinyBrainBot-360M-A75M-v6-Base | 383 M (75 M activos) | no disponible | 43,29 | 37,97 | no disponible | Hugging Face |
| SmolLM2-360M | 362 M | no disponible | 56,30 | 38,31 | no disponible | Hugging Face |
| LFM-2.5-350M-Base | 355 M | no disponible | 45,16 | 41,13 | no disponible | Hugging Face |

El modelo destaca por su bajo numero de parametros activos (36 M frente a los 75 M de la version anterior o los 362 M densos de SmolLM2-360M), lo que reduce el coste computacional por token a cambio de peores resultados en HellaSwag y PIQA. En ARC-Easy y ARC-Challenge supera a su predecesor directo.

## Limitaciones y advertencias

- Es un modelo base: continua texto y no mantiene conversaciones ni sigue instrucciones de chat.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para documentos largos o dialogos extensos.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Rendimiento bajo en conocimiento general y razonamiento (MMLU 24,65, CommonsenseQA 22,03), muy por debajo de modelos densos del mismo tamano en varias tareas.
- Riesgo elevado de alucinacion y de continuaciones incoherentes por su reducido tamano y su naturaleza de modelo base.
- Sesgos conocidos: no disponible; al entrenarse sobre corpus web (DCLM, fineweb-edu, GitHub, Wikipedia) es probable que herede sesgos de esas fuentes, aunque el autor no los documenta.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (campo `verified: false` en el model-index).
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin ajuste de instrucciones no es adecuado para produccion directa sin un post-entrenamiento adicional.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-260m-a35m-base
- Modelo predecesor TinyBrainBot-360M-A75M-v6-Base: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-base
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
