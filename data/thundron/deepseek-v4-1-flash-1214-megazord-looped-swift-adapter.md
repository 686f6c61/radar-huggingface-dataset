# thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter

## Resumen

DeepSeek-V4.1-Flash-1214 Megazord Looped + Swift es un adaptador LoRA de tipo "recurrent-depth" publicado por el usuario thundron sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo de mezcla de expertos (MoE) multimodal con capacidad de vision, razonamiento y tool calling. El adaptador no es un modelo independiente: se carga sobre el modelo base y anade un bucle de profundidad recurrente en las capas L24-L35, un compresor de cadenas de razonamiento ("Offline Swift") y un mecanismo de latido armonico adaptativo ("phase_latch") que decide dinamicamente si se ejecuta una, dos o tres pasadas de profundidad. Su tamano es de aproximadamente 31,5 millones de parametros (unos 126 MB en FP32, unos 63 MB en BF16), lo que lo convierte en un anadido muy ligero sobre un modelo de peso considerable.

La relevancia del adaptador radica en que mejora la eficiencia de la inferencia sin degradar la calidad: las pruebas publicadas muestran una reduccion del 14 % en la longitud media de las cadenas de razonamiento en HumanEval+ manteniendo el 90,24 % de aciertos frente al 91,46 % del modelo base en precision completa, y una mejora estadisticamente significativa del NLL de validacion (p < 1e-6) al activar la tercera pasada de profundidad. Ademas, preserva la salida exacta en T=1 y congela las capas de lectura L38-L39 para no romper la decodificacion especulativa DSpark del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA rank-16 sobre transformer MoE con bucle recurrente (L24-L37), mecanismo "WorkspaceEntry" y compresion de trazas CoT |
| Parametros totales | ~31,5 M parametros en el adaptador (~63 MB BF16 / ~126 MB FP32) |
| Parametros activos | no disponible (el adaptador no declara el numero de activos del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base se referencia con 1M KV en la variante EXL3) |
| Tipos de cuantizacion | El adaptador se distribuye en BF16/FP32; existen variantes GGUF GSQ-RCO y EXL3 del mismo adaptador |
| Idiomas soportados | Ingles, chino, ruso, italiano y frances (segun la model card) |
| Licencia | MIT |
| Formato de pesos | MLX (libreria mlx); tambien disponible como GGUF y EXL3 en repositorios hermanos |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 sobre las capas L24-L35 del modelo base, que forman el bucle recurrente ("core") con un WorkspaceEntry rank-128 y un parametro de inicializacion b_init_scale=12.0. Las capas L36-L37 actuan como "coda" con LoRA de rango 16, mientras que las capas L38-L39 quedan estrictamente congeladas para preservar la decodificacion especulativa DSpark de 5 tokens del modelo base. Los 384 expertos enrutados MXFP4 permanecen congelados (KLD = 0.000 frente al original), lo que garantiza que la divergencia se concentra solo en las capas densas del adaptador.

El entrenamiento combina una mezcla "Offline Swift" de trazas concisas verificadas en sandbox (561 filas con Codeforces stdin/stdout, DAPO-Math con \boxed{}, KodCode con py_assert, y trazas de ejecucion con estado), seleccionadas por Best-of-N de la respuesta mas corta correcta y decontaminadas con 13-gramas (0/561 de contaminacion). Los objetivos de entrenamiento incluyen Dual Progressive Margin (Pass 2 < Pass 1 < Pass 0), Partial-Span Anchor Dropout (0.35), CoT Clause Elision (0.35 x 0.20) y anclaje KL sobre los 128 tokens top del teacher (lam_kl=0.1). El mecanismo adaptive harmonic phase_latch decide mediante senales libres de T=1 (divergencia inter-stream en L35 con hc_mult=4 y EMA de entropia del logit con ema_alpha=0.08, warmup W=512 y latch duro a 2048) si se debe pasar a T=2 o T=3 sin coste computacional adicional de decidir.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think) controlable mediante IDs de control definidos en el modelo base.
- Razonamiento multi-paso y decodificacion iterativa en profundidad (T=1, T=2, T=3) con activacion dinamica segun la incertidumbre del modelo.
- Generacion de codigo y validacion en tareas de programacion competitiva (Codeforces), matemáticas (DAPO-Math) y aserciones de codigo Python (KodCode).
- Tool calling y function calling, heredados del modelo base DeepSeek-V4.1-Flash-1214.
- Capacidades agenticas y multi-step, con encadenamiento de herramientas y ejecucion de trazas.
- Vision: el pipeline es image-text-to-text y el adaptador conserva el soporte multimodal del modelo base.
- Multilingue: ingles, chino, ruso, italiano y frances.
- Decodificacion especulativa compatible (DSpark) al congelar L38-L39.
- Compresion de cadenas de razonamiento ("Swift") que reduce la longitud de las respuestas sin degradar sustancialmente la exactitud.

## Casos de uso

- Atencion al cliente automatizada: se puede desplegar sobre el modelo base con el adaptador activo en T=1 para mantener respuestas exactas y latencia baja, y activar T=2/T=3 cuando la entropia del logit indique incertidumbre, lo que permite contestar consultas complejas con mayor profundidad de razonamiento sin penalizar las conversaciones sencillas.
- Generacion de codigo en produccion: la reduccion del 14 % en longitud de cadenas de razonamiento y el mantenimiento del 90 % en HumanEval+ permiten integrar el adaptador en pipelines de CI/CD para revision automatica de codigo y generacion de parches con menor consumo de tokens.
- Razonamiento matematico y resolución de problemas competitivos: gracias a las trazas de DAPO-Math y Codeforces en el entrenamiento, el adaptador esta ajustado para problemas con respuesta verificable (\boxed{}, stdin/stdout).
- Agentes multi-paso con tool calling: el modo thinking y la profundidad adaptativa encajan con tareas que requieren planificacion iterativa, como automatizacion de navegadores o llamadas encadenadas a APIs.
- Despliegue en Apple Silicon: el formato MLX y el tamano reducido del adaptador (126 MB) permiten ejecutar el modelo base con el adaptador en Macs con chip M-series, algo relevante para prototipado local y demos.
- Evaluacion de robustez y censura: los repositorios hermanos incluyen variantes "uncensored" (a 1.20 de abliteration) que, combinadas con este adaptador, sirven para estudiar sesgos y comportamientos del modelo base en entornos controlados.
- Investigacion sobre inferencia adaptativa: el mecanismo phase_latch y el bucle de profundidad recurrente sirven como caso de estudio para tecnicas de early-exit y computo condicional en modelos MoE.

## Benchmarks y rendimiento

Resultados de validacion multi-brazo sobre 40 filas estratificadas (NLL y KL frente al modelo base en T=1):

| Brazo | NLL medio (menor mejor) | Delta NLL vs base T=1 | KL medio vs base T=1 |
|---|---:|---:|---:|
| Base stock (T=1, bit-exact) | 0.4361 | 0.0000 | 0.0000 |
| Control 1 pasada misma LoRA (T=1) | 0.4259 | -0.0102 | 0.0035 |
| Bucle T=2 (omega=0.0) | 0.4300 | -0.0062 | 0.0150 |
| Bucle T=3 (omega=0.0) | 0.4237 | -0.0125 | 0.0101 |
| Bucle T=3 + LoopCD (omega=0.3) | 0.4261 | -0.0100 | 0.0128 |

Significancia estadistica (test exacto de signos, dos colas, N=40):

| Comparacion | Victorias / Derrotas | p-valor exacto |
|---|---:|---:|
| T=3 vs base T=1 | 36 / 4 | < 1e-6 |
| T=3 vs control 1 pasada | 29 / 11 | 0.006427 |
| T=3 + LoopCD vs base T=1 | 33 / 7 | 0.000042 |
| T=3 + LoopCD vs control 1 pasada | 14 / 26 | 0.080690 |

Evaluacion downstream en llama.cpp: con los LoRA densos L24-L37 plegados en IQ2_XXS-Engram-Q3_K (2.38 bpw) sobre HumanEval+ (164/164), la longitud mediana de la completacion baja de 340.5 a 293.0 tokens (-13.95 %) manteniendo el 90.24 % (148/164) de aciertos frente al 91.46 % (150/164) del modelo base en precision completa (McNemar exacto p = 0.727).

## Requisitos de hardware

- VRAM estimada para el adaptador: ~63 MB en BF16 y ~126 MB en FP32, despreciable frente al modelo base.
- VRAM total: depende del modelo base DeepSeek-V4.1-Flash-1214. La variante EXL3 publicada en repositorio hermano ocupa 108.5 GiB (1.55 bpw + 1.50 bpw DSpark + vision + 1M KV) y esta pensada para una sola DGX Spark.
- GPU recomendadas: DGX Spark (108.5 GiB) para la variante EXL3; para las variantes GGUF se requiere hardware con suficiente memoria para el modelo base cuantizado segun el tamano de tier elegido.
- Consumer GPU: no disponible en la informacion proporcionada; no hay confirmacion de que el modelo base completo quepa en GPU de consumo tipo RTX 4090.
- Opciones de despliegue: MLX para Apple Silicon; llama.cpp y Ollama para las variantes GGUF GSQ-RCO; EXL3 para DGX Spark.
- Latencia y throughput: no disponible en la informacion proporcionada; el mecanismo phase_latch anade coste nulo de decision (zero-FLOP) y el modo T=1 mantiene la salida bit-exact.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 Megazord Looped + Swift (este) | ~31,5 M el adaptador (depende del base) | no disponible | MIT | Hugging Face, variantes MLX/GGUF/EXL3 |
| DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible (1M KV en variante EXL3) | no disponible | Hugging Face (deepseek-ai) |
| Megazord-Abliterated-Patch (repositorio hermano) | 4,4 GB (patch rank-2, 82 dense writers) | no disponible | MIT | Hugging Face |
| Megazord-Looped-Swift-GSQ-RCO-GGUF (repositorio hermano) | no disponible | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- El adaptador se ha entrenado y validado sobre un conjunto de 40 filas estratificadas; la significancia estadistica es favorable, pero la cobertura de dominios fuera de codigo y matematicas de competicion es limitada.
- La seleccion de idiomas (en, zh, ru, it, fr) no esta verificada por evaluacion independiente en la model card; el soporte real en ruso, italiano y frances puede variar.
- El adaptador es una modificacion no oficial del modelo base; no hay garantia de compatibilidad con futuras versiones del modelo base ni de que DeepSeek respalde su uso.
- El modo T=3 y T=2 aumenta el coste computacional por token; el mecanismo phase_latch intenta mitigarlo pero no elimina la posibilidad de que entren en juego en consultas que no lo requieran.
- Existen variantes "uncensored" con abliteration (1.20) que pueden incrementar el riesgo de contenido danino; estas variantes son responsabilidad del usuario.
- Las capas de lectura L38-L39 estan congeladas, lo que limita la capacidad del adaptador de corregir errores de salida del modelo base en esas capas.
- Riesgo de alucinacion heredado del modelo base; el adaptador no incluye un modulo de verificacion factual por si mismo.
- La licencia MIT del adaptador no exime del cumplimiento de los terminos del modelo base subyacente.

## Enlaces

- Hugging Face (este adaptador): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio hermano (Abliterated Patch): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- Repositorio hermano (GGUF limpio): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF
- Repositorio hermano (GGUF uncensored): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- Repositorio hermano (EXL3 DGX Spark limpio): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3
- Repositorio hermano (EXL3 DGX Spark uncensored): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3
- Articulos referenciados: arXiv:2608.07935, arXiv:2610.02185, arXiv:2611.11901
- Imagen de portada: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter/resolve/main/assets/megazord_looped_swift_harmonic.png
