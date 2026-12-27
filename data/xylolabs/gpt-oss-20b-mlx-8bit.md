# Xylolabs/gpt-oss-20b-MLX-8bit

## Resumen

Xylolabs/gpt-oss-20b-MLX-8bit es una cuantizacion en 8 bits en formato MLX del modelo openai/gpt-oss-20b, publicada por Xylolabs el 26 de noviembre de 2026 y actualizada el 26 de diciembre de 2026. Su proposito es ofrecer una version del modelo base lista para ejecutarse con la libreria mlx-lm en hardware Apple Silicon, reduciendo el peso de los pesos a 12,076 GB y manteniendo una fidelidad alta respecto al modelo original, medida por divergencia KL frente a WikiText-2, conversacion y texto reservado.

El modelo base es un modelo de lenguaje conversacional de OpenAI orientado a generacion de texto, con capacidad de razonamiento y de agentes. Esta cuantizacion permite ejecutarlo en equipos Mac con memoria unificada, sin necesidad de GPU CUDA ni de convertir manualmente los pesos. La publicacion es relevante porque Xylolabs reporta una divergencia KL media de 0,0575 y una concordancia Top-1 del 86,9 %, superando a la conversion de referencia de mlx-lm en 6 bits (0,1005 y 81,6 % respectivamente) con un incremento de tamano de solo 304 MB.

La licencia es Apache 2.0, lo que permite uso comercial y modificacion, aunque el autor anade ficheros USAGE_POLICY y NOTICE con condiciones adicionales que deben revisarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base openai/gpt-oss-20b) |
| Parametros totales | no disponibles |
| Parametros activos | no disponibles |
| Longitud de contexto | 32.000 tokens (segun la model card; el modelo base puede soportar mas) |
| Tipos de cuantizacion | 8 bits (MLX); existen variantes de 3, 4 y 6 bits del mismo autor |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (con ficheros LICENSE, USAGE_POLICY y NOTICE) |
| Formato de pesos | safetensors, libreria mlx, tag 4-bit declarado en los metadatos de HF (el titulo y la model card indican 8 bits) |
| Tamano de los pesos | 12,076 GB |
| Tamano del repositorio | 12,1 GB |
| Libreria de inferencia | mlx-lm (version recomendada 0.32.2) |
| Pipeline | text-generation |

Nota: los metadatos de Hugging Face incluyen la etiqueta "4-bit" mientras que el titulo, la model card y la tabla de precisión indican 8 bits. La discrepancia procede del propio repositorio.

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base openai/gpt-oss-20b en la informacion proporcionada. Se sabe que es un modelo de generacion de texto de proposito general publicado por OpenAI, del que derivan cuantizaciones comunitarias como la presente.

El trabajo especifico de Xylolabs es una cuantizacion post-entrenamiento a 8 bits en formato MLX, orientada a mlx-lm. El autor mide la fidelidad mediante divergencia KL de las probabilidades del siguiente token frente al modelo original, sobre WikiText-2, conversacion y texto reservado, y reporta concordancia Top-1. No se documenta el metodo de cuantizacion (por ejemplo, granularidad de grupo ni calibracion) en la informacion disponible.

Segun los datos del autor, la cuantizacion en 8 bits obtiene una divergencia KL media de 0,0575 con 12,076 GB, frente a 0,1005 de la conversion 6 bits de mlx-lm (con expertos MXFP4 y 6 bits afines) con 11,772 GB. Otras variantes publicadas por Xylolabs ocupan 9,981 GB (3 bits, KL 0,1245, Top-1 77,6 %), 11,468 GB (4 bits, KL 0,1097, Top-1 79,4 %) y 11,772 GB (6 bits, KL 0,0720, Top-1 84,9 %).

## Capacidades

- Generacion de texto y conversacion multiturno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y comportamiento de agente: la model card promete ejecucion mediante prompts dirigidos a agentes de codigo, lo que sugiere soporte para flujos de trabajo con herramientas; no se detallan las capacidades concretas de function calling en la informacion disponible.
- Contexto de hasta 32.000 tokens.
- Etiquetas think: el modelo base gpt-oss se asocia habitualmente a un modo de razonamiento explicito; la informacion proporcionada no detalla su comportamiento en esta cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con mlx-lm en un equipo Apple Silicon para generar respuestas conversacionales sin conexion a servidores externos, aprovechando la ventana de 32.000 tokens para mantener contexto de conversacion prolongado.
- Automatizacion de tareas de codigo en local: integrar el modelo en un agente de programacion que resuelva peticiones de edicion de codigo con el contexto del repositorio, siempre que la memoria unificada del equipo permita cargar los 12,076 GB de pesos.
- Prototipado de pipelines de agentes sin GPU CUDA: usar la cuantizacion como modelo de razonamiento en flujos de varios pasos en entornos macOS, donde la alternativa seria un servidor remoto.
- Procesamiento de documentos largos: resumir, extraer informacion o responder preguntas sobre documentos de hasta 32.000 tokens en estaciones de trabajo Apple.
- Evaluacion comparativa de cuantizaciones: emplear esta version como referencia de alta fidelidad (KL 0,0575, Top-1 86,9 %) frente a las variantes de 3, 4 y 6 bits del mismo autor para medir el impacto de la cuantizacion en una tarea concreta.
- Ayuda a la redaccion y resumen en entornos de privacidad estricta: procesar textos internos localmente, ya que los pesos se ejecutan en el propio dispositivo y no requieren enviar datos a servicios externos.
- Docencia e investigacion: estudiar el efecto de la cuantizacion en modelos de 20B ejecutandolos en portatiles con memoria unificada, usando las metricas KL y Top-1 publicadas como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican metricas de fidelidad de cuantizacion:

| Variante | Tamano (GB) | KL medio | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 9,981 | 0,1245 | 77,6 % |
| Xylolabs MLX 4-bit | 11,468 | 0,1097 | 79,4 % |
| Xylolabs MLX 6-bit | 11,772 | 0,0720 | 84,9 % |
| mlx-lm RTN 6-bit (expertos MXFP4 + 6b affine) | 11,772 | 0,1005 | 81,6 % |
| Xylolabs MLX 8-bit | 12,076 | 0,0575 | 86,9 % |
| halley-ai 6-bit (gs=32) | 18,308 | 0,1311 | 78,4 % |

Metodologia segun el autor: la KL compara las probabilidades del siguiente token frente al modelo original sobre WikiText-2, conversacion y texto reservado; menor es mejor. Top-1 mide la frecuencia con la que ambos modelos eligen el mismo siguiente token.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos ocupan 12,076 GB; hace falta margen adicional para la cache KV y el runtime de MLX, por lo que se recomienda disponer de al menos 16 GB de memoria unificada para contexto moderado y 24 GB o mas para acercarse a los 32.000 tokens.
- GPU: la libreria MLX esta disenada para Apple Silicon (series M1 a M4 en adelante); no funciona en GPUs NVIDIA o AMD de escritorio.
- No cabe en GPUs de consumo tradicionales con menos de 16 GB de VRAM; en Mac equivale a equipos con 16 GB o mas de memoria unificada.
- Otras opciones de despliegue: llama.cpp, Ollama, vLLM o TGI no estan soportadas para este formato MLX; para esos entornos habria que buscar conversiones GGUF u otras del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-8bit | no disponibles (base openai/gpt-oss-20b) | 32.000 tokens | KL 0,0575; Top-1 86,9 % | Apache 2.0 | MLX / mlx-lm |
| Xylolabs/gpt-oss-20b-MLX-6bit | no disponibles | 32.000 tokens | KL 0,0720; Top-1 84,9 % | Apache 2.0 | MLX / mlx-lm |
| halley-ai/gpt-oss-20b-MLX-6bit-gs32 | no disponibles | no disponible | KL 0,1311; Top-1 78,4 % | no disponible | MLX |
| openai/gpt-oss-20b | no disponibles | no disponible | referencia original | Apache 2.0 | transformadores y otros formatos |

La comparativa directa con el modelo base no es posible en terminos de precisión porque su tamano de pesos y su rendimiento en benchmarks no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- Discrepancia documental: los tags de Hugging Face declaran "4-bit" mientras que el titulo, la model card y la tabla indican 8 bits. Conviene verificar los ficheros antes de desplegar.
- La cuantizacion introduce degradacion respecto al modelo original; el autor cuantifica un KL medio de 0,0575 y una concordancia Top-1 del 86,9 %, lo que implica que aproximadamente uno de cada ocho tokens diferira del modelo sin cuantizar en las tareas evaluadas.
- Riesgo de alucinacion inherente al modelo base; no se reportan evaluaciones de robustez factual en la informacion disponible.
- No se documentan idiomas soportados ni datos de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio incluye USAGE_POLICY y NOTICE con condiciones adicionales que deben revisarse antes de produccion.
- Dependencia de plataforma: solo es utilizable en Apple Silicon mediante mlx-lm; no es portable a CUDA sin reconvertir los pesos.
- No se publican datos de latencia, throughput ni rendimiento en benchmarks estandar, por lo que la planificacion de capacidad en produccion requerira pruebas propias.
- El pipeline y los tags indican text-generation y conversational, pero no hay detalle sobre function calling, modo de razonamiento o soporte de herramientas en esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 3-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Comparativa de terceros (halley-ai): https://huggingface.co/halley-ai/gpt-oss-20b-MLX-6bit-gs32
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-8bit/
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del repositorio: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit/blob/main/BENCHMARKS.md
