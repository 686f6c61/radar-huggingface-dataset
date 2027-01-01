# SLM-Records/nkthebass__tinybrainbot-25m-v4-base

## Resumen

TinyBrainBot-25M-v4-Base es un modelo de lenguaje de 25 millones de parametros entrenado desde cero sobre 11.000 millones de tokens por el autor SLM-Records (nkthebass), como parte de la serie TinyBrainBot v4. Es un modelo base: su funcion es continuar texto, sin ajuste por instrucciones ni post-entrenamiento con RLHF o DPO. Emplea una arquitectura transformer con atencion por consultas agrupadas (GQA) y un vocabulario de 14.000 tokens.

El modelo cuenta con 25,2 millones de parametros en el transformer y 5,4 millones adicionales en un embedding con pesos atados (30,6 millones en total, tal como reflejan los metadatos del Hub). Su relevancia reside en la eficiencia: con menos de la mitad de parametros y un presupuesto de entrenamiento muy inferior al de Pythia-70M (11B frente a 300B tokens), supera a Pythia-70M en 10 de las 13 tareas evaluadas (empata en una) y obtiene una media de 38,5 frente a 35,9.

Esta pensado para experimentacion en entornos con recursos muy limitados, investigacion sobre leyes de escalado en modelos pequenos y despliegue en dispositivos donde el peso del modelo (0,2 GB en el repositorio) es la restriccion principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA |
| Parametros totales | 30.554.496 (25,2M en el transformer + 5,4M en embedding atado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repositorio); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de nueva creacion con atencion por consultas agrupadas (GQA), disenado para reducir el coste de memoria de la cache KV durante la inferencia. El vocabulario es de 14.000 tokens y la capa de embedding esta atada a la de salida, lo que explica la diferencia entre los 25,2 millones de parametros del transformer y los 30,6 millones totales.

El preentrenamiento se realizo sobre 11.000 millones de tokens procedentes de una mezcla de conjuntos de datos publicos: FineWeb-Edu y DCLM-Baseline (corpus web filtrado), Wikipedia, Cosmopedia (texto sintetico), FineMath y MegaMath-Web-Pro-Max (matematicas), FinePDFs-Edu, the-stack-smol (codigo), Project Gutenberg y BookCorpusOpen (libros). No se menciona el uso de RLHF ni DPO: es un modelo estrictamente base. Tampoco se especifican en la informacion disponible la profundidad, el numero de cabezas ni la longitud de contexto de entrenamiento.

## Capacidades

- Generacion de texto por continuacion de secuencia (modelo base, sin seguimiento de instrucciones).
- Razonamiento basico de sentido comun y conocimiento cientifico elemental, segun los resultados de 0-shot en ARC, SciQ, OpenBookQA, HellaSwag y PIQA.
- Competencia linguistica limitada en ingles, medida en LAMBADA (23,4) y BoolQ (58,8).
- Exposicion a codigo durante el entrenamiento (the-stack-smol), aunque no se publican evaluaciones especificas de programacion.
- Exposicion a contenido matematico (FineMath, MegaMath, MathQA como banco de evaluacion).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Investigacion sobre leyes de escalado y eficiencia de datos: el modelo sirve como punto de referencia para estudiar cuantas tareas se pueden resolver con 25M de parametros y 11B de tokens, dado que se publican resultados comparables con Pythia-31M y Pythia-70M bajo el mismo harness.
- Experimentos academicos de interpretabilidad: su tamano reducido permite entrenar variantes y analizar activaciones internas en una sola GPU de consumo, algo inviable con modelos de miles de millones de parametros.
- Generacion de texto de apoyo en dispositivos muy limitados: con 0,2 GB de pesos y formato GGUF, cabe en Raspberry Pi, telefonos o equipos sin GPU para completar frases y parrafos cortos en ingles.
- Pruebas de pipelines de evaluacion (lm-eval-harness): sirve como modelo de humo para validar que un entorno de evaluacion funciona antes de lanzar modelos grandes, gracias a su rapidez de carga y ejecucion.
- Base para ajuste fino barato: al ser un modelo base con licencia Apache 2.0, puede servir de punto de partida para adaptaciones de dominio (por ejemplo, continuacion de texto en un corpus tecnico concreto) con un presupuesto de computo minimo.
- Demostraciones educativas de entrenamiento desde cero: el autor documenta el proceso para un modelo de 25M, lo que lo hace util como caso practico en cursos de preentrenamiento de LLMs.
- Prototipado de cuantizacion: al estar disponible en GGUF, permite medir el impacto de distintas cuantizaciones en un modelo pequeno antes de trasladar la metodologia a otros mayores.

## Benchmarks y rendimiento

Resultados 0-shot declarados por el autor con EleutherAI lm-eval-harness v0.4.13, hasta 2.000 ejemplos por tarea, `acc_norm` cuando la tarea lo reporta y `acc` en caso contrario. Todos los modelos fueron evaluados por el autor bajo la misma configuracion. Los valores marcados como declarados no estan verificados de forma independiente.

| Benchmark (0-shot) | TinyBrainBot-25M-v4 | Pythia-31M | Pythia-70M |
|---|---:|---:|---:|
| ARC-Easy | 42,7 | 33,7 | 36,0 |
| ARC-Challenge | 24,9 | 21,0 | 21,8 |
| SciQ | 65,9 | 51,5 | 56,4 |
| OpenBookQA | 31,2 | 26,8 | 25,4 |
| MMLU | 23,7 | 22,9 | 22,9 |
| HellaSwag | 37,2 | 33,6 | 33,8 |
| PIQA | 60,2 | 56,6 | 59,2 |
| WinoGrande | 52,6 | 49,3 | 52,9 |
| Social IQa | 37,2 | 35,1 | 35,4 |
| CommonsenseQA | 20,3 | 19,7 | 19,8 |
| LAMBADA (OpenAI) | 23,4 | 17,8 | 23,4 |
| BoolQ | 58,8 | 51,0 | 59,6 |
| MathQA | 21,9 | 19,5 | 20,4 |
| Media | 38,5 | 33,7 | 35,9 |

La model card incluye ademas las metricas de precision bruta (raw acc) para ARC-Easy (47,3), ARC-Challenge (21,0), SciQ (73,7), OpenBookQA (17,2), HellaSwag (32,5), PIQA (60,0) y MathQA (23,2). El modelo gana a Pythia-70M en 10 de las 13 tareas, empata en LAMBADA y pierde en WinoGrande y BoolQ.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los 30,6M de parametros (unos 122 MB de pesos); con cuantizacion GGUF de 8 o 4 bits el peso puede bajar de 30 MB, mas la cache KV, cuyo tamano depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona correctamente en CPU y en GPUs integradas. En GPU dedicada, incluso modelos de gama de entrada como una GTX 1650 o superiores son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo y tambien en CPU (Raspberry Pi, portatiles sin GPU).
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp, LM Studio, Ollama (via GGUF), y servidores compatibles con endpoints del Hub y text-generation-inference segun los tags del repositorio. La model card menciona explicitamente llama.cpp, LM Studio y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano, se espera inferencia en tiempo real incluso en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Tokens de entrenamiento | Media 0-shot (13 tareas) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| TinyBrainBot-25M-v4-Base | 30,6M (25,2M transformer) | 11B | 38,5 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Pythia-31M | 31M | No disponible en la informacion | 33,7 | Apache 2.0 | Hugging Face |
| Pythia-70M | 70M | 300B | 35,9 | Apache 2.0 | Hugging Face |

La comparativa se limita a Pythia-31M y Pythia-70M, los dos modelos de referencia usados por el autor en la model card. No se dispone de datos de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no responde ordenes ni sigue formatos de conversacion de forma fiable; solo continua texto.
- Solo soporta ingles; el rendimiento en otros idiomas es, a priori, muy bajo o nulo.
- Riesgo alto de alucinacion y de incoherencia: con 25M de parametros, la coherencia en generaciones largas es limitada y no debe usarse como fuente de hechos.
- Resultados de MMLU (23,7), CommonsenseQA (20,3) y ARC-Challenge (24,9) proximos al azar o a heuristicas simples; el modelo no tiene capacidad de razonamiento complejo.
- No se especifica la longitud de contexto en la informacion disponible; planificar los usos asumiendo contextos cortos.
- No hay capacidades de tool calling, agentes, vision ni audio.
- Los benchmarks son autoevaluados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero conviene revisar las licencias de los conjuntos de entrenamiento (algunos, como the-stack-smol o cosmoedia, tienen condiciones propias que pueden afectar a usos derivados).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay ecosistema de usuarios ni soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/nkthebass__tinybrainbot-25m-v4-base
- Repositorio del autor en la model card: https://huggingface.co/nkthebass/tinybrainbot-25m-v4-base
- Datasets de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/HuggingFaceTB/cosmopedia, https://huggingface.co/datasets/HuggingFaceTB/finemath, https://huggingface.co/datasets/OctoThinker/MegaMath-Web-Pro-Max, https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu, https://huggingface.co/datasets/bigcode/the-stack-smol, https://huggingface.co/datasets/manu/project_gutenberg, https://huggingface.co/datasets/lucadiliello/bookcorpusopen
- Harness de evaluacion: https://github.com/EleutherAI/lm-evaluation-harness
- Papers o blogs adicionales: no disponibles en la informacion proporcionada.
