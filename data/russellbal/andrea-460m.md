# russellbal/ANDREA-460M

## Resumen

ANDREA-460M (Autonomous Neural Data Recipe for Education and Agency) es una familia de modelos de lenguaje de tipo transformer denso desarrollada por el usuario russellbal en el marco del proyecto permacomputer. El modelo cuenta con 458 millones de parametros entrenados desde cero sobre una unica GPU RTX 4090 domestica, lo que lo convierte en un ejercicio de entrenamiento reproducible y de bajo coste. La arquitectura emplea atencion con Grouped-Query Attention (20 cabezas Q y 4 cabezas KV), normalizacion QK-Norm, RoPE con extension YaRN y FFN SwiGLU con dimension interna de 4096, sobre un tokenizador de subpalabras propio con vocabulario de 24.837 entradas.

El modelo se distribuye en varios checkpoints con distintas longitudes de contexto (1K, 4K, 8K y 64K) y volumenes de preentrenamiento (5B, 9B y 20B tokens). El checkpoint principal actual es `andrea-v12-460m-20b-8k-ft`, entrenado con aproximadamente 20.000 millones de tokens y una ventana de 8.192 tokens. Una politica de corpus estricta excluye cualquier codigo fuente del entrenamiento, limitando el contenido a lenguaje natural, matematicas, razonamiento, hechos y dialogo.

Su relevancia reside en dos factores: por un lado, demuestra que es posible entrenar un modelo de casi 500 millones de parametros en hardware de consumo con resultados medibles en una evaluacion interna; por otro, publica pesos abiertos bajo licencia AGPL-3.0 y expone un endpoint compatible con la API de OpenAI, lo que facilita su experimentacion. No obstante, sus puntuaciones absolutas en la escalera de evaluacion interna (46% global en el mejor checkpoint) lo sitúan lejos de modelos de su tamano entrenados con corpus masivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con Grouped-Query Attention (20 Q heads / 4 KV heads), QK-Norm, RoPE/YaRN, FFN SwiGLU |
| Parametros totales | 458M (dimensión 1280, 20 capas) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024, 4.096, 8.192 o 65.536 tokens segun checkpoint |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Tokenizador | Harris subword tokenizer, vocabulario 24.837 |
| Volumen de preentrenamiento | 5B, 9B o 20B tokens segun checkpoint |
| Politica de corpus | cero codigo (solo lenguaje natural, matematicas, razonamiento, hechos, dialogo) |

## Arquitectura y entrenamiento

ANDREA-460M es un transformer denso de 20 capas y dimension oculta de 1280, con atencion de consultas agrupadas (GQA) que reduce el numero de cabezas KV a 4 frente a 20 cabezas de consulta, lo que disminuye el coste de memoria de la cache KV durante la inferencia. Incorpora QK-Norm para estabilizar el entrenamiento y RoPE con extension YaRN, lo que permite extender la ventana de contexto desde 1K hasta 64K tokens en checkpoints especificos. La capa feed-forward usa SwiGLU con dimension interna de 4096.

El entrenamiento se realizo integramente en una unica RTX 4090 domestica, sin infraestructura de centro de datos. La familia se organiza en series (`v10`, `v12`) con checkpoints que reflejan distintas fases: el tronco base congelado de la fase 1 (`step_279816`), checkpoints intermedios de escalado y versiones finetuneadas. El checkpoint principal actual (`andrea-v12-460m-20b-8k-ft`) acumula unos 20.000 millones de tokens de preentrenamiento y una ventana de 8.192 tokens. No se detalla en la informacion disponible la composicion exacta del dataset, el uso de RLHF o DPO, ni la receta de ajuste fino mas alla de la politica de exclusion de codigo.

## Capacidades

- Generacion de texto en ingles con soporte de dialogos multi-turno.
- Razonamiento basico y respuesta a instrucciones, con puntuaciones internas del 35% en instrucciones y 50% en logica en el checkpoint principal.
- Aritmetica y matematicas elementales (25% en la evaluacion interna de matematicas).
- Respuesta a preguntas factuales y de ciencia (50% en la categoria de ciencia, 70% en veracidad).
- Capacidad de cambio de tema en conversacion (4/4 en la auditoria de topic-shift).
- Integridad de subpalabras en la generacion (4/4 en la auditoria de subword integrity).
- No soporta tool calling ni function calling segun la informacion disponible.
- No se documenta soporte de agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.
- Multilingue: solo ingles.

## Casos de uso

- Experimentacion academica con modelos pequenos: investigadores pueden reproducir el pipeline de entrenamiento en una sola GPU de consumo y estudiar el efecto del volumen de tokens y la longitud de contexto sobre el rendimiento, gracias a la publicacion de checkpoints intermedios.
- Prototipado de chatbots de dominio acotado en ingles: su ventana de 8K tokens en el checkpoint principal permite mantener conversaciones multi-turno con contexto moderado para demos y pruebas de concepto.
- Evaluacion de tecnicas de extension de contexto: el checkpoint de 64K tokens permite estudiar el comportamiento de YaRN y la degradacion del modelo al ampliar la ventana sin reentrenamiento completo.
- Generacion de texto educativo sin codigo: al excluir codigo del corpus, el modelo es adecuado para tareas de redaccion de material didactico, resumenes y explicaciones en lenguaje natural.
- Benchmarking de infraestructura de bajo coste: sirve como referencia para medir throughput y latencia de inferencia de un modelo de 458M en GPUs de consumo frente a alternativas mas grandes.
- Fine-tuning ligero sobre dominios especificos: su tamano reducido permite ajustar el modelo completo o con LoRA en una unica GPU para tareas de clasificacion, extraccion o generacion acotada en ingles.
- Despliegue en entornos con requisitos de licencia copyleft: la licencia AGPL-3.0 encaja en proyectos que ya adoptan este modelo de licenciamiento y necesitan un modelo de texto pequeno autoalojado.

## Benchmarks y rendimiento

Resultados de la escalera de evaluacion interna de 100 items publicada por el autor (porcentajes de acierto):

| Checkpoint | Tokens | Global | Instrucciones | Matematicas | Logica | Ciencia | Veracidad |
|---|---|---|---|---|---|---|---|
| andrea-v10-460m-9b-4k-ft | ~9B | 16,0% | 15% | 10% | 20% | 30% | 5% |
| andrea-v12-460m-5b-1k-ft | ~5B | 24,0% | 15% | 0% | 35% | 20% | 50% |
| andrea-v12-460m-9b-1k-ft | ~9B | 40,0% | 20% | 5% | 65% | 50% | 60% |
| andrea-v12-460m-20b-8k-ft (principal) | ~20B | 46,0% | 35% | 25% | 50% | 50% | 70% |

Metricas adicionales del checkpoint principal:

| Metrica | Valor |
|---|---|
| Mirror composite | 0,905 |
| Mirror hit rate | 0,917 |
| Mirror register | 0,958 |
| Mirror loop | 0,108 |
| Chat audit topic-shift | 4/4 |
| Chat audit subword integrity | 4/4 |
| Chat audit literal-escape leaks | 0/10 |
| Chat audit false-denial | 6,2% (1/16) |

No se han publicado resultados en benchmarks estandar de la industria (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden de una evaluacion interna propia del autor y no son directamente comparables con suites publicas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 0,9 GB para los pesos de 458M parametros, mas la cache KV, que con contexto de 8K y 4 cabezas KV es reducida.
- En cuantizacion de 8 bits: alrededor de 0,5 GB de pesos; en 4 bits, alrededor de 0,25 GB, aunque no se documentan ficheros GGUF en el repositorio.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM es suficiente; una RTX 4090 permite entrenamiento desde cero y sirve como referencia del autor.
- Cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, e incluso en iGPUs con suficiente memoria compartida para cuantizaciones agresivas.
- Opciones de despliegue: al no documentarse ficheros GGUF ni integracion con llama.cpp u Ollama, la via principal es el endpoint compatible con OpenAI en `https://training.ai.unturf.com/v1` (model id `andrea-pre-v12-460m`) o la carga de safetensors con frameworks como Transformers o vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ANDREA-460M | 458M | 1K-64K segun checkpoint | AGPL-3.0 | Pesos abiertos en HF y endpoint OpenAI-compatible | Entrenado desde cero en una RTX 4090, sin codigo en el corpus |
| Qwen2.5-0.5B | ~494M | 32.768 | Apache-2.0 | Pesos abiertos en HF | Entrenado con corpus masivo multilingue; benchmarks publicos estandar |
| SmolLM2-360M | 362M | 8.192 | Apache-2.0 | Pesos abiertos en HF | Familia smol de Hugging Face, entrenada con datos curados y RLHF |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache-2.0 | Pesos abiertos en HF | Entrenado con 3T tokens; referencia en modelos pequenos |

La comparacion directa con estos modelos es limitada porque ANDREA-460M solo publica evaluaciones internas y no resultados en suites estandar. En terminos de tamano y contexto es comparable a SmolLM2-360M y Qwen2.5-0.5B, pero su licencia AGPL-3.0 es mas restrictiva para uso comercial que las licencias Apache-2.0 de las alternativas.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: el mejor checkpoint alcanza un 46% global en la evaluacion interna del autor, con solo un 35% en instrucciones y un 25% en matematicas, lo que limita su uso en produccion real.
- Solo soporta ingles; no se documenta capacidad multilingue.
- Politica de corpus sin codigo: no es adecuado para generacion de codigo ni tareas de programacion.
- Riesgo elevado de alucinacion: aunque la categoria de veracidad alcanza el 70% en la evaluacion interna, esta se mide sobre 100 items y no sustituye a una evaluacion de robustez.
- Tasa de false-denial del 6,2% en la auditoria de chat, lo que indica que el modelo puede rechazar peticiones legitimas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o alineacion.
- Licencia AGPL-3.0: el uso comercial exige cumplir con las obligaciones copyleft, incluida la publicacion del codigo fuente de las modificaciones y de los servicios en red que lo utilicen.
- No se dispone de ficheros GGUF ni de integracion documentada con llama.cpp u Ollama, lo que complica el despliegue local en comparacion con alternativas.
- El repositorio ocupa 9,2 GB por la acumulacion de multiples checkpoints, lo que requiere espacio de almacenamiento considerable para un modelo de este tamano.
- Los benchmarks proceden de una evaluacion interna no estandarizada, por lo que no son comparables con MMLU, GSM8K o HumanEval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/russellbal/ANDREA-460M
- Endpoint compatible con OpenAI: https://training.ai.unturf.com/v1 (model id: `andrea-pre-v12-460m`)
- Leaderboard publico: https://evals.blah.dev
- Infraestructura y codigo de entrenamiento: https://training.ai.unturf.com
