# VisualInference/Qwen4-35B-A3B-MLX-3bit-32GB

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). Segun la model card de esta ficha, se trata de un modelo multimodal que acepta texto, imagen y video como entrada y genera texto, con 56,8 mil millones de parametros almacenados y aproximadamente 3 mil millones activos por token. La version aqui descrita es una cuantizacion mixta de 3 bits realizada por VisualInference para su uso en Apple Silicon mediante la libreria mlx-vlm.

Esta build concreta resuelve un problema practico: permitir ejecutar un modelo MoE multimodal de gran tamano en Macs con 32 GB de memoria unificada. El autor mantiene la torre de vision en bf16 y aplica una receta de precision variable por modulo, logrando 20,8 GiB de pesos con una media de 3,20 bits por peso, frente a los 23,5 GiB de las builds uniformes de 3 bits. El modelo base se distribuye bajo licencia Apache 2.0.

La relevancia actual de esta ficha radica en que demuestra una estrategia de cuantizacion selectiva orientada a hardware de consumo, con mediciones de perdida held-out y comprobaciones de tareas publicadas por el autor. No obstante, se trata de un artefacto derivado de un modelo base del que no se aportan especificaciones tecnicas completas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal; transformer con atencion lineal, hiper-conexiones, atencion dispersa con indexador y torre de vision |
| Parametros totales | 55.964.637.075 (55,96B segun safetensors); 56,8B segun la model card |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits mixto: 3-bit affine (grupos de 128 y 64) en expertos enrutados; 2-bit affine en tabla n-gram; 6-bit affine en atencion, expertos compartidos, embeddings y cabeza de salida; 8-bit affine en router y compuerta; bf16 en torre de vision, normas y convoluciones cortas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato mlx-vlm; tamano del repo 22,4 GB (20,8 GiB de pesos) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen con 40 capas y 256 expertos enrutados por capa, segun los datos de la receta de cuantizacion. Incluye ademas atencion lineal, hiper-conexiones, un indexador de atencion dispersa, expertos compartidos, una tabla de embeddings n-gram por capa (en la capa 2) y una cabeza de prediccion multi-token. La torre de vision procesa imagen y video. El modelo base declara capacidades de razonamiento configurable mediante el parametro `reasoning_effort` del chat template, con niveles `xhigh`, `high`, `low` y `off`.

Sobre el entrenamiento del modelo original no se aportan datos en la informacion disponible: no se especifican el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La build aqui descrita es una cuantizacion post-entrenamiento con redondeo al vecino mas cercano y sin calibracion. La receta asigna precision de forma selectiva: la tabla n-gram, que se lee en pocas filas por token, recibe 2 bits; los expertos enrutados, que concentran el conocimiento, se mantienen a 3 bits; y todo lo que atraviesa cada token (atencion, expertos compartidos, embeddings, router) recibe 6 u 8 bits. La cabeza de prediccion multi-token (0,9B) no se incluye porque mlx-vlm no la carga. El archivo `config.json` detalla la cuantizacion de cada modulo y el script de la receta esta en `extras/`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada multimodal: texto, imagen y video; salida exclusivamente de texto.
- Razonamiento configurable mediante `reasoning_effort` (`xhigh`, `high`, `low`, `off`); `enable_thinking=False` equivale a `off`.
- Generacion de codigo, con comprobacion en HumanEval (36/40 en la muestra del autor).
- Razonamiento matematico, con comprobacion en GSM8K (49/50 en la muestra del autor).
- Comprension de imagenes y video mediante la torre de vision conservada en bf16.
- Tokenizador compatible con Hugging Face incluido en `tokenizer-compat/`, sin necesidad de `trust_remote_code`.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac de 32 GB: el modelo cabe en memoria unificada con 20,8 GiB de pesos y permite conversaciones multi-turno sin conexion, usando mlx-vlm como runtime.
- Analisis de documentos con imagenes: la torre de vision en bf16 permite pasar capturas, diagramas o paginas escaneadas junto a instrucciones de texto y obtener resumenes o extracciones.
- Generacion de codigo en el editor: con 46,3 tok/s de decodificacion medidos en un M4 Pro, es viable como autocompletado o generacion de funciones en flujos de desarrollo locales.
- Resolucion de problemas matematicos paso a paso: el modo de razonamiento configurable permite ajustar el esfuerzo de calculo segun la dificultad, reservando `low` para consultas simples.
- Procesamiento por lotes en local: la cuantizacion de 3 bits reduce el coste de memoria y permite ejecutar tareas de resumen o clasificacion sobre corpus pequenos en hardware Apple Silicon.
- Prototipado de aplicaciones multimodales: al cargarse con mlx-vlm y un tokenizador compatible sin codigo remoto, sirve para validar pipelines de imagen-texto antes de desplegar el modelo completo en servidores.
- Evaluacion de estrategias de cuantizacion: la receta por modulo y las mediciones de perdida held-out publicadas lo convierten en referencia para estudiar el impacto de la precision selectiva en MoE multimodales.

## Benchmarks y rendimiento

El autor publica comprobaciones de tareas sobre muestras pequenas, no benchmarks completos. Se reproducen tal cual:

| Prueba | Resultado | Condiciones |
|---|---|---|
| GSM8K | 49/50 (1 incorrecto, 0 truncados) | 50 problemas repartidos uniformemente, coincidencia numerica exacta, `reasoning_effort` low, limite de 2.000 tokens, greedy |
| HumanEval | 36/40 (2 incorrectos, 2 truncados razonando) | Tests ejecutados, `reasoning_effort` low, limite de 2.000 tokens, greedy |
| Perdida held-out frente al original | +0,135 ± 0,044 nats (+14,5% de perplejidad) | 40.920 tokens de WikiText-2 test y codigo de la libreria estandar de Python, teacher-forced, intervalos bootstrap pareados al 95% |
| Perdida de referencia (bf16 original) | 1,611 nats por token | Misma maquina, ejecucion capa por capa |
| Velocidad de decodificacion | 46,3 tok/s | Mac mini M4 Pro 48 GB, prompt corto, greedy |
| Memoria pico | 21,6 GiB | Smoke test con prompts cortos y una imagen de 640x400 |

No se han publicado resultados de benchmarks estandar (MMLU, MMLU-Pro u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 20,8 GiB de pesos; pico medido de 21,6 GiB en el smoke test. Disenado para Macs con 32 GB de memoria.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior; el autor midio en un Mac mini M4 Pro de 48 GB.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 32 GB; no se dispone de datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: mlx-vlm (libreria principal, instalable desde el repositorio de Neywa-Labs) con el comando `mlx_vlm.generate` o la API de Python `load`/`generate`; requiere ademas `tiktoken`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,3 tok/s de decodificacion en M4 Pro con prompt corto y decodificacion greedy; velocidad de prefill de 390 tok/s para un prompt de 233 tokens con `prefill_step_size` de 2048 (dato parcial en la informacion disponible).
- Ajustes relevantes: permitir al menos 1.000 tokens por turno con razonamiento activado, ya que el razonamiento consume `max_tokens`; muestreo recomendado por Qwen de temperatura 1.0, top_p 0.95 y top_k 20 con thinking, y temperatura 0.7, top_p 0.8, top_k 20 y penalizacion de presencia 1.5 sin thinking.

## Comparativa con modelos similares

| Build | Memoria objetivo | Pesos (GiB) | Bits por peso | Vision | Notas |
|---|---|---|---|---|---|
| 3bit-32GB (esta ficha) | 32 GB | 20,8 | 3,20 | Si | Cuantizacion mixta, perdida +0,135 nats frente al original |
| 2bit-24GB (mismo autor) | 24 GB | 13,6 | 2,08 | no disponible | Build hermana |
| 4bit-36GB (mismo autor) | 36 GB | no disponible | no disponible | no disponible | Build hermana en subida |
| mlx-community 3bit | 36 GB | 23,5 | 3,6 | Si | 3 bits uniforme |
| mlx-community 3bit-text | 36 GB | 22,7 | 3,5 | No | Sin vision |
| mlx-community 4bit | 48 GB | 29,9 | 4,6 | Si | 4 bits uniforme |
| bf16 original (Qwen) | 105,8 GiB de pesos | 105,8 | 16 | Si | Referencia de perdida: 1,611 nats/token |

No se dispone de comparacion con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible: +0,135 ± 0,044 nats por token (+14,5% de perplejidad) frente al modelo original en la muestra evaluada.
- Las comprobaciones de GSM8K y HumanEval usan muestras pequenas (50 y 40 problemas) y el propio autor indica que sirven para separar una build funcional de una rota, no como benchmark.
- No hay linea base en la misma maquina para esas tareas, porque el original en bf16 no cabe para generacion en un Mac de 32 GB.
- La cabeza de prediccion multi-token no se incluye, por lo que no se puede aprovechar la decodificacion especulativa que habilita en el modelo original.
- El razonamiento consume tokens de `max_tokens`; con limites bajos las respuestas pueden truncarse durante el razonamiento, como ocurrio en 2 de los 40 casos de HumanEval.
- Solo se soporta el runtime mlx-vlm; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base en la documentacion proporcionada.
- Licencia Apache 2.0, que permite uso comercial; conviene revisar igualmente la licencia del modelo base enlazada por el autor.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/VisualInference/Qwen4-35B-A3B-MLX-3bit-32GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Build hermana 2bit-24GB: https://huggingface.co/VisualInference/Qwen4-35B-A3B-MLX-2bit-24GB
- Build hermana 4bit-36GB: https://huggingface.co/VisualInference/Qwen4-35B-A3B-MLX-4bit-36GB
- Build de referencia mlx-community 3bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit
- Build de referencia mlx-community 3bit-text: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit-text
- Build de referencia mlx-community 4bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
