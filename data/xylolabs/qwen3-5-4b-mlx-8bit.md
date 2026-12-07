# Xylolabs/Qwen3.5-4B-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-4B-MLX-8bit es una cuantizacion de 8 bits del modelo Qwen/Qwen3.5-4B, empaquetada en formato MLX para su ejecucion en hardware de Apple Silicon. La desarrolla Xylolabs, un tercero independiente del equipo de Qwen, y no introduce cambios en la arquitectura ni en los pesos originales mas alla de la reduccion de precision a 8 bits con el objetivo de reducir el espacio en disco y la memoria unificada necesaria para la inferencia.

El modelo base Qwen3.5-4B es un modelo multimodal de tipo image-text-to-text con 4.205.751.296 parametros (aproximadamente 4,2 mil millones), disenado para tareas conversacionales, razonamiento y comprension de imagenes. Esta version cuantizada ocupa 4,47 GB en disco y mantiene una ventana de contexto de 32K segun la tabla de recomendaciones de hardware de la model card.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de 4B en equipos Mac con memoria unificada, manteniendo una calidad muy cercana a la referencia BF16: la divergencia KL frente a BF16 es de 0,001834 en WikiText-2 con un 97,71% de acuerdo top-1, y de 0,000964 en el conjunto held-out con un 98,19% de acuerdo top-1. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun la tabla de recomendaciones de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (esta version); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Qwen3.5-4B mas alla de su naturaleza multimodal (pipeline image-text-to-text) y de su familia (qwen3_5). No se especifica si emplea attention lineal, mezcla de expertos, atencion completa o hibrida, ni el numero de capas, dimensiones ocultas o cabezas de atencion. Tampoco se documentan los datos de entrenamiento del modelo original: numero de tokens, composicion del corpus, fases de RLHF o DPO ni innovaciones tecnicas como decodificacion especulativa.

Lo que si documenta el autor es el proceso de cuantizacion: se parte de los pesos BF16 de Qwen/Qwen3.5-4B y se aplica una cuantizacion de 8 bits optimizada para MLX, con evaluacion de la degradacion mediante divergencia KL y acuerdo top-1 frente a la referencia BF16. El modelo conserva el modo de razonamiento (thinking) activado por defecto en la plantilla de chat, y puede desactivarse con la opcion `enable_thinking: false` en la configuracion de la plantilla.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento con modo thinking activado por defecto; se puede desactivar para respuestas directas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Ejecucion nativa en Apple Silicon mediante la libreria mlx-lm (comandos `mlx_lm.generate` y `mlx_lm.chat`).

## Casos de uso

- Asistente conversacional local en Mac: con 4,47 GB en disco y 32K de contexto, el modelo se ejecuta integramente en memoria unificada de un Apple Silicon, permitiendo un chatbot privado sin conexion a servicios externos.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text, puede recibir una imagen y texto y generar una respuesta descriptiva o razonada, util para prototipos de vision por computador en local.
- Razonamiento asistido en el escritorio: el modo thinking por defecto permite obtener cadenas de razonamiento para problemas de logica o matematicas antes de la respuesta final, con la opcion de desactivarlo cuando se prioriza latencia.
- Prototipado rapido de aplicaciones MLX: los desarrolladores pueden integrar el modelo en scripts Python con mlx-lm para validar flujos multimodales antes de pasar a produccion.
- Educacion e investigacion: su licencia Apache 2.0 y su tamano contenido facilitan su uso en entornos academicos para experimentos de evaluacion de cuantizacion y de modelos multimodales pequenos.
- Evaluacion comparativa de cuantizaciones: el autor publica variantes de 3, 4, 6 y 8 bits con metricas KL y top-1, lo que permite escoger el equilibrio tamano/calidad segun la memoria disponible del equipo.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,47 GB | 0,001834 | 97,71% | 0,000964 | 98,19% |
| Xylolabs MLX 6-bit | 3,577 GB | 0,002671 | 97,22% | 0,002062 | 97,76% |
| Xylolabs MLX 4-bit | 2,415735784 GB | 0,036317 | 89,99% | 0,041188 | 90,05% |
| Xylolabs MLX 3-bit | 2,248 GB | 0,095749 | 85,72% | 0,097673 | 85,25% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el archivo pesa 4,47 GB; se recomienda al menos 8 GB de memoria unificada libre para cargar los pesos y el contexto, aunque la model card solo documenta configuraciones de 128, 256 y 512 GB.
- Hardware objetivo: Apple Silicon (M-series) con memoria unificada; la model card lista explicitamente equipos de 128, 256 y 512 GB.
- GPU NVIDIA/AMD: no soportadas por esta distribucion, que depende de MLX; para CUDA habria que usar los pesos originales de Qwen en otro formato.
- Cabe en consumer GPU: no aplica, ya que MLX esta disenado para Apple Silicon; en MacBooks con 16-32 GB de memoria unificada deberia caber, aunque no esta documentado por el autor.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4,2B | 32K | MLX 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4,2B | 32K (segun tabla del autor) | MLX 4-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-4B-MLX-6bit | 4,2B | 32K (segun tabla del autor) | MLX 6-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,2B | No disponible | Safetensors BF16 | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, Llama o Gemma de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una degradacion pequena pero medible frente a BF16 (KL de 0,001834 en WikiText-2, 97,71% de acuerdo top-1); para tareas de alta precision puede ser preferible el modelo base en BF16.
- Solo es ejecutable con MLX en Apple Silicon; no es portable a CUDA, ROCm ni CPU convencional sin reconvertir los pesos.
- No se documentan los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B; no se han publicado evaluaciones especificas de fidelidad factual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen/Qwen3.5-4B; conviene revisar los terminos del modelo original y el archivo NOTICE del repositorio.
- El modelo piensa por defecto, lo que incrementa la latencia si no se desactiva el modo thinking.
- El repositorio tiene muy pocas descargas (108) y ningun like en el momento de la consulta, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
