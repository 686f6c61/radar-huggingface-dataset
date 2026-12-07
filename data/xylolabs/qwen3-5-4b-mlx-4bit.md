# Xylolabs/Qwen3.5-4B-MLX-4bit

## Resumen

Qwen3.5-4B-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base es un transformer multimodal de Qwen con 4.205.751.296 parametros (aproximadamente 4,2 mil millones), capaz de procesar entradas de imagen y texto y generar respuestas conversacionales. La cuantizacion reduce el peso del repositorio a 2,4 GB (2,42 GB en el archivo principal), lo que permite desplegarlo en equipos con memoria unificada modesta.

El interes de esta ficha radica en que combina tres elementos poco habituales: un modelo de la familia Qwen 3.5, una cuantizacion agresiva a 4 bits con metricas de degradacion publicadas (KL de 0,036317 en WikiText-2 y 90,05% de top-1 en held-out frente al BF16 de referencia) y un runtime especifico para hardware Apple mediante la libreria MLX. No es un modelo nuevo entrenado desde cero, sino una distribucion optimizada del modelo base, y su utilidad depende enteramente de las capacidades del Qwen3.5-4B original.

La relevancia practica esta en el binomio tamano-rendimiento: con 2,42 GB ocupa menos que muchos modelos de 3B en FP16 y mantiene una fidelidad alta respecto al original segun las metricas del autor. Esta pensado para desarrolladores que trabajan en macOS con chips de la serie M y necesitan un modelo multimodal conversacional local, sin depender de GPUs dedicadas ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del base no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (esta publicacion); el autor ofrece tambien 3, 6 y 8 bits en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm) |
| Tamano del repositorio | 2,4 GB (archivo 4-bit: 2,42 GB) |
| Modelo base | Qwen/Qwen3.5-4B |
| Modalidades de entrada | Imagen y texto |
| Runtime | MLX (mlx-lm) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.5-4B; solo confirma que se trata de un modelo de la familia Qwen 3.5 con pipeline image-text-to-text, es decir, un transformer multimodal que acepta imagenes y texto como entrada. El numero de parametros (4.205.751.296) corresponde a los pesos del checkpoint cuantizado, no a una variante MoE, y no se especifica ninguna innovacion de atencion o decodificacion en la informacion disponible.

El entrenamiento original del modelo base no esta documentado en esta publicacion: no se indica el volumen de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si documenta el autor es el proceso de cuantizacion: se parte de los pesos BF16 de Qwen/Qwen3.5-4B y se aplica una cuantizacion a 4 bits con evaluacion de divergencia KL frente a la referencia BF16. La model card menciona que el 2026-12-01 se reemplazaron los pesos de 4 bits, mejorando la KL en WikiText-2 de 0,074396 a 0,036317 y la KL en held-out de 0,076745 a 0,041188. El modelo conserva el modo de razonamiento (thinking) activado por defecto, con la posibilidad de desactivarlo mediante configuracion de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat integrada en mlx-lm.
- Procesamiento de imagenes junto a texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y conversaciones que combinan ambos modos.
- Modo de razonamiento (thinking) activado por defecto; se puede desactivar con `--chat-template-config '{"enable_thinking": false}'` para respuestas directas.
- Razonamiento de varios pasos derivado del modo thinking del modelo base.
- Capacidades de codigo y matematicas: no documentadas en esta publicacion, dependen del modelo base Qwen3.5-4B.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; el campo de idiomas figura como no disponible.
- Ejecucion local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.

## Casos de uso

- Asistente conversacional local en macOS: con 2,42 GB y 32K de contexto, el modelo cabe en la memoria unificada de un Mac con chip de la serie M y permite mantener conversaciones largas sin salir del equipo, util para prototipado y demos offline.
- Analisis de imagenes en escritorio: al aceptar entradas image-text-to-text, sirve para describir capturas, extraer informacion de diagramas o responder preguntas sobre documentos escaneados en flujos de trabajo locales.
- Razonamiento asistido con modo thinking: para tareas que requieren varios pasos (planificacion, descomposicion de problemas) se puede dejar el modo de razonamiento activo y revisar la traza; para respuestas rapidas se desactiva y se reduce la latencia.
- Prototipado de aplicaciones MLX: desarrolladores que construyen apps para macOS o iOS con mlx-lm pueden usar este checkpoint como modelo de referencia para validar pipelines multimodales antes de pasar a variantes de 6 u 8 bits.
- Evaluacion de cuantizaciones: las metricas publicadas (KL y top-1 frente a BF16) permiten usar este modelo como caso de estudio para decidir entre 3, 4, 6 u 8 bits segun el compromiso entre 2,25 GB y 4,47 GB de peso.
- Generacion de texto en entornos con memoria limitada: equipos con 16-32 GB de memoria unificada pueden ejecutar el modelo en 4 bits donde una variante BF16 de 8 GB no cabria con comodidad.
- Educacion e investigacion: servir como modelo pequeno y multimodal para experimentos de prompting, evaluacion de sesgos o comparativas de cuantizacion en hardware de consumo.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Se reproducen a continuacion:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit (esta publicacion) | 2,42 GB | 0,036317 | 89,99% | 0,041188 | 90,05% |
| MLX 8-bit | 4,469633989 GB | 0,001834 | 97,71% | 0,000964 | 98,19% |
| MLX 6-bit | 3,577 GB | 0,002671 | 97,22% | 0,002062 | 97,76% |
| MLX 3-bit | 2,248 GB | 0,095749 | 85,72% | 0,097673 | 85,25% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, MMMU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 2,42 GB de pesos en 4 bits; con overhead de runtime MLX y cache KV para 32K de contexto conviene reservar entre 4 y 8 GB de memoria unificada segun la longitud de las secuencias.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card lista explicitamente configuraciones de 128 GB, 256 GB y 512 GB, aunque por tamano el modelo es viable en equipos con bastante menos memoria.
- GPU dedicadas (NVIDIA, AMD): no soportadas por este formato; MLX esta disenado para el silicio de Apple. Para CUDA habria que recurrir a otras cuantizaciones del modelo base.
- Despliegue: `mlx-lm` mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-4bit (esta ficha) | 4,21 B | 32K | MLX 4 bits, 2,42 GB | Apache 2.0 | Multimodal; metricas de cuantizacion publicadas |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4,21 B | 32K | MLX 8 bits, 4,47 GB | Apache 2.0 | Mayor fidelidad (KL 0,001834), casi el doble de peso |
| Xylolabs/Qwen3.5-4B-MLX-6bit | 4,21 B | 32K | MLX 6 bits, 3,58 GB | Apache 2.0 | Punto intermedio (KL 0,002671) |
| Xylolabs/Qwen3.5-4B-MLX-3bit | 4,21 B | 32K | MLX 3 bits, 2,25 GB | Apache 2.0 | Menor peso, degradacion notable (KL 0,095749) |
| Qwen/Qwen3.5-4B (base) | 4,21 B | no disponible | safetensors BF16 | Apache 2.0 | Referencia de fidelidad; mayor peso |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon mediante MLX; no es portable a CUDA, ROCm ni CPU convencional sin reconvertir los pesos.
- La cuantizacion a 4 bits introduce degradacion medible: 89,99% de top-1 en WikiText-2 y 90,05% en held-out frente al BF16, con KL de 0,036317 y 0,041188 respectivamente. Para tareas sensibles a la precision conviene valorar la variante de 6 u 8 bits.
- El modo thinking esta activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explicitamente.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue especifico de esta cuantizacion; deben evaluarse sobre el modelo base.
- La model card no documenta soporte de tool calling ni de agentes; no asumir estas capacidades sin validacion previa.
- Licencia Apache 2.0, que permite uso comercial, pero las modificaciones deben reflejarse en el archivo NOTICE segun indica el autor.
- El repositorio tiene 218 descargas y 1 like en el momento de la consulta: es una publicacion reciente con poca validacion comunitaria.
- Las fechas de creacion (2026-12-01) y actualizacion (2026-12-06) son las que figuran en Hugging Face; verificar la vigencia de los pesos antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- Documentacion de mlx-lm: no disponible como enlace en la informacion proporcionada
