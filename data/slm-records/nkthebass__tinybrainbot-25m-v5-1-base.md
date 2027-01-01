# SLM-Records/nkthebass__tinybrainbot-25m-v5.1-base

## Resumen

TinyBrainBot-25M-v5.1-Base es un modelo de lenguaje de 25 millones de parametros entrenado desde cero por el autor nkthebass (repositorio SLM-Records) sobre 12,6 mil millones de tokens. Se trata de un transformer decoder-only con 25,2 millones de parametros en el cuerpo del modelo y una matriz de embeddings atada de 5,4 millones para un vocabulario de 14.000 tokens, lo que da un total de 30.554.496 parametros. Es la continuacion de TinyBrainBot-25M-v4-Base con la receta v5.1, que anade una fase final de decaimiento de learning rate sobre preguntas de ciencia, libros de texto escolares, texto denso en hechos y matematicas reales.

El modelo resuelve un objetivo de investigacion muy concreto: servir de punto de partida base (no instruido) para experimentos de escala reducida en entrenamiento desde cero, evaluacion de recetas de datos y estudio de tecnicas como GQA (grouped-query attention) o decodificacion especulativa en modelos por debajo de los 50 millones de parametros. Su interes actual radica en que es completamente reproducible con hardware de consumo: el repositorio ocupa 0,2 GB y el modelo cabe en cualquier GPU modesta o incluso en CPU.

No es un modelo destinado a produccion ni a tareas generativas complejas: sus resultados en benchmarks (MMLU 24,46 %, CommonsenseQA 22,69 %) reflejan las limitaciones propias de su escala. Su valor esta en la transparencia de la receta de entrenamiento, la licencia Apache 2.0 y la disponibilidad de pesos en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA |
| Parametros totales | 30.554.496 (25,2 M en el transformer + 5,4 M de embeddings atados, vocabulario 14k) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible (rango de cuantizaciones no especificado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Tokens de entrenamiento | 12,6B |
| Libreria | transformers |

## Arquitectura y entrenamiento

Modelo transformer decoder-only entrenado desde cero ("from-scratch") con atencion de consultas agrupadas (GQA). El cuerpo del transformer tiene 25,2 millones de parametros y los embeddings estan atados a la cabeza de salida, sumando 5,4 millones adicionales para un vocabulario de 14.000 tokens. El entrenamiento se realizo sobre 12,6 mil millones de tokens extraidos de un conjunto de datasets publicos: fineweb-edu, dclm-baseline-1.0, Wikipedia, cosmopedia, smollm-corpus, finemath, MegaMath-Web-Pro-Max, finepdfs-edu, the-stack-smol, project gutenberg, bookcorpusopen, DCLM-Ultra-1.1, FactBase-DCLM, gooaq, eli5, finephrase, OpenMathInstruct-2 y orca-math-word-problems-200k, entre otros.

La receta v5.1 incluye una fase final de decaimiento (final decay) sobre datos de preguntas y respuestas de ciencia, libros de texto escolares, texto denso en hechos y matematicas reales. No se indica el uso de RLHF ni DPO, coherente con ser un modelo base (base, no instruct). El autor señala un cambio de pesos el 27 de noviembre: la primera subida terminaba con un refuerzo aritmetico de 200 millones de tokens que elevaba ArithMark-3 a 46,7, pero los conjuntos ocultos de aritmetica del Open SLM Leaderboard no confirmaron esa cifra; la version actual conserva solo una parte ligera de ese refuerzo (ArithMark-3 en 39,2).

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de un prompt continuo.
- Razonamiento basico de sentido comun y conocimiento enciclopedico elemental, limitado por la escala.
- Aritmetica sencilla y problemas de matematica escolar (ArithMark-3 evaluado).
- Comprension de lecturas cortas en tareas de opcion multiple (ARC, SciQ, OpenBookQA).
- No dispone de tool calling, function calling ni soporte de agentes; es un modelo base sin post-entrenamiento instructivo.
- No es multilingue: solo ingles.
- Sin capacidades de vision, audio ni modo de pensamiento (thinking mode).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.

## Casos de uso

- Investigacion sobre recetas de datos a pequena escala: usar el modelo como linea base reproducible para comparar mezclas de datasets (DCLM, fineweb-edu, cosmopedia) frente a la receta v5.1, dado que el autor documenta datasets y fase de decaimiento.
- Experimentos de eficiencia y GQA: emplear el modelo para medir el impacto de la atencion de consultas agrupadas en modelos de ~30 M de parametros con limites de presupuesto computacional.
- Evaluacion de decodificacion especulativa: servir de "draft model" de 25 M en sistemas especulativos emparejados con un modelo mayor, ya que el coste por token es minimo y los pesos ocupan ~0,2 GB.
- Pruebas de quantizacion y despliegue en edge: validar pipelines GGUF en dispositivos sin GPU (Raspberry Pi, movil, CPU) usando una carga inferior a 60 MB en cuantizacion de 4 bits.
- Benchmarking automatizado con lm-eval-harness: el autor documenta el uso de EleutherAI lm-eval-harness v0.4.13 en float32 con todos los ejemplos de cada tarea, por lo que sirve como referencia repetible en CI para pipelines de evaluacion.
- Educacion y divulgacion: ilustrar el impacto de la escala y de la longitud de entrenamiento (Chinchilla) con un modelo entrenado desde cero sobre 12,6B tokens en hardware asequible.
- Exploracion de pre-entrenamiento con datos de matematicas: el historial de v4 a v5.1 y el caso del refuerzo aritmetico retirado (ArithMark-3 de 46,7 no confirmado frente a 39,2) es material de estudio sobre sobreajuste a conjuntos de evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (EleutherAI lm-eval-harness v0.4.13, 0-shot, float32, todos los ejemplos de cada tarea; ArithMark-3 con el script oficial bencharithmark-3.py en float32). Se comparan con la version anterior, 25M-v4:

| Benchmark (0-shot) | 25M-v5.1 | 25M-v4 |
|---|---:|---:|
| ARC-Easy (acc_norm) | 46,89 | 42,09 |
| ARC-Easy (raw acc) | 53,11 | 46,84 |
| ARC-Challenge (acc_norm) | 30,12 | 24,91 |
| ARC-Challenge (raw acc) | 26,79 | 20,99 |
| HellaSwag (acc_norm) | 29,78 | 28,86 |
| HellaSwag (raw acc) | 27,98 | 27,41 |
| PIQA (acc_norm) | 62,02 | 60,23 |
| PIQA (raw acc) | 62,24 | 59,96 |
| OpenBookQA (acc_norm) | 32,00 | 31,20 |
| OpenBookQA (raw acc) | 19,00 | 17,20 |
| SciQ (acc_norm) | 64,10 | 65,90 |
| SciQ (raw acc) | 73,20 | 73,70 |
| WinoGrande (acc) | 52,96 | 52,57 |
| BoolQ (acc) | 52,26 | 57,77 |
| LAMBADA OpenAI (acc) | 24,30 | 22,78 |
| MMLU (acc) | 24,46 | 23,69 |
| CommonsenseQA (acc) | 22,69 | 20,31 |
| Social IQa (acc) | 37,05 | 37,15 |
| ArithMark-3 (acc_norm) | 39,20 | 35,20 |
| Open SLM Leaderboard Intelligence Index | 16,64 | 12,54 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (30,6 M de parametros, ~122 MB de pesos), ~61 MB en fp16/bf16 y ~20-35 MB en cuantizacion GGUF de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 3060/4060/4090 sin aprovechar su capacidad, y tambien en GPUs integradas.
- Cabe en cualquier GPU de consumo e incluso en CPU; el cuello de botella no sera la memoria sino la latencia.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama con los pesos GGUF, y text-generation-inference o endpoints compatibles segun los tags del Hub. Soporte de vLLM no confirmado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas formales con otros modelos de ~25 M en la informacion disponible. Como referencias del mismo orden de magnitud, la propia tabla del autor compara el modelo con la version previa:

| Aspecto | 25M-v5.1 | 25M-v4 | Referencias de orden similar |
|---|---|---|---|
| Parametros totales | 30.554.496 | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| ARC-Easy (acc_norm) | 46,89 | 42,09 | no disponible |
| MMLU (acc) | 24,46 | 23,69 | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Formato | safetensors, GGUF | no disponible | no disponible |

## Limitaciones y advertencias

- Escala muy reducida (30,6 M de parametros): las tasas de acierto en MMLU (24,46 %), CommonsenseQA (22,69 %) y LAMBADA (24,30 %) son cercanas a o por debajo del nivel de azar en varias tareas, por lo que el riesgo de alucinacion y de texto incoherente es alto.
- Solo inglés; no dispone de datos ni evaluacion en castellano.
- Es un modelo base sin post-entrenamiento instructivo: no sigue instrucciones ni mantiene una conversacion fiable sin tecnicas externas o fine-tuning.
- La longitud de contexto no esta declarada en la informacion disponible, lo que impide dimensionar casos de uso con prompts largos.
- El autor retiro un refuerzo aritmetico previo porque los conjuntos ocultos del Open SLM Leaderboard no confirmaron la ganancia sobre ArithMark-3; los benchmarks declarados por el autor no estan verificados (verified: false en model-index).
- Restriccion de licencia: Apache 2.0 permite uso comercial, pero el bajo rendimiento lo desaconseja en produccion sin fine-tuning.
- Repositorio con pocas descargas y cero likes en el momento de la consulta; comunidad e soporte minimos.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/nkthebass__tinybrainbot-25m-v5.1-base
- Version anterior citada: https://huggingface.co/nkthebass/tinybrainbot-25m-v4-base
- Datasets: HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0, HuggingFaceTB/cosmopedia, HuggingFaceTB/smollm-corpus, HuggingFaceTB/finemath, OctoThinker/MegaMath-Web-Pro-Max, HuggingFaceFW/finepdfs-edu, bigcode/the-stack-smol, nvidia/OpenMathInstruct-2, microsoft/orca-math-word-problems-200k (todos en Hugging Face)
- Papers, blogs, demos y repos adicionales: no disponible en la informacion proporcionada
