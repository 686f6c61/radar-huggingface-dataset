# Xylolabs/Qwen3-4B-MLX-8bit

## Resumen

Qwen3-4B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen3-4B de Alibaba Qwen, publicada por Xylolabs. El modelo base Qwen3-4B es un transformer denso de 4.022.468.096 parametros (unos 4.000 millones) disenado para generacion de texto, razonamiento y conversacion, con soporte de modo de razonamiento mediante etiquetas think. Esta version concreta no altera la arquitectura ni el entrenamiento del original: solo comprime los pesos a 8 bits para ejecutarse de forma nativa en el framework MLX de Apple.

La relevancia de esta ficha esta en el formato: MLX es la pila de computacion de Apple para silicio unificado (serie M), y las cuantizaciones MLX permiten ejecutar modelos en Mac sin GPU dedicada. El autor publica una tabla de fidelidad frente a la referencia BF16 con divergencia KL y acuerdo top-1, lo que permite evaluar la perdida de calidad de forma cuantitativa antes de adoptar los pesos.

El repositorio ocupa 4,3 GB y esta bajo licencia Apache 2.0, la misma del modelo base. El contexto declarado en la tabla de recomendacion de hardware es de 32K tokens, aunque la model card no documenta de forma explicita la ventana de contexto maxima del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits en formato MLX; el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-4B original, un transformer denso de aproximadamente 4.000 millones de parametros. No se introduce ningun cambio arquitectonico respecto al modelo base: la unica transformacion es la cuantizacion de pesos a 8 bits para el runtime MLX. La model card no documenta el proceso de cuantizacion mas alla de indicar que se trata de una relacion base_model_relation: quantized y que los cambios respecto al original se listan en un fichero NOTICE.

Tampoco se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas especificas mas alla del modo de razonamiento con etiquetas think que el modelo activa por defecto. El autor si aporta una evaluacion de fidelidad de la cuantizacion frente a la referencia BF16, con divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que constituye el dato tecnico mas relevante de esta publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat propia de Qwen3.
- Modo de razonamiento activado por defecto mediante etiquetas think; se puede desactivar con la opcion de configuracion de plantilla de chat enable_thinking: false.
- Razonamiento paso a paso y respuesta directa, segun se active o no el modo de pensamiento.
- Ejecucion nativa en Apple silicon mediante mlx-lm, con comandos de generacion y de chat por linea de comandos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo se ejecuta con mlx-lm sobre memoria unificada de Apple silicon, lo que permite desplegar un chatbot privado sin enviar datos a la nube. Es adecuado por su tamano contenido (4,3 GB) y su plantilla de chat integrada.
- Generacion de texto asistida en el escritorio: con el comando mlx_lm.generate se puede integrar en scripts y herramientas de linea de comandos para redactar, resumir o transformar texto en local.
- Razonamiento con control de coste: el modo de pensamiento por defecto permite obtener cadenas de razonamiento en tareas que lo requieran, y la opcion enable_thinking: false permite respuestas directas y mas rapidas cuando no se necesita deliberacion.
- Prototipado e investigacion en entornos Apple: la tabla de fidelidad frente a BF16 (KL y top-1) permite comparar el impacto de la cuantizacion de 8 bits con las variantes de 3, 4 y 6 bits del mismo autor antes de fijar una configuracion.
- Educacion y demostraciones: el modelo cabe en equipos con 128 GB de memoria unificada segun la tabla del autor, lo que facilita su uso en aulas y talleres con hardware Apple estandar.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye CSV y graficas de divergencia KL y acuerdo top-1 por tamano, utiles para estudiar el compromiso entre tamano y calidad en el runtime MLX.
- Despliegue en pipelines de generacion de texto: al ser un modelo de pipeline text-generation con licencia Apache 2.0, puede integrarse en servicios internos que corran sobre infraestructura Apple.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye una evaluacion de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,001937 | 97,88% | 0,001214 | 98,56% | 0,001736 | 97,89% |
| Xylolabs MLX 6-bit | 3,366 GB | 0,004043 | 97,16% | no disponible | no disponible | 0,003486 | 97,42% |
| Xylolabs MLX 4-bit | 2,318 GB | 0,060429 | 89,18% | 0,047676 | 92,04% | 0,067858 | 88,93% |
| Xylolabs MLX 3-bit | 2,039 GB | 0,157093 | 84,89% | no disponible | no disponible | 0,138248 | 85,34% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 4,3 GB; el autor recomienda ejecutarlos en equipos Apple silicon con 128 GB, 256 GB o 512 GB de memoria unificada.
- GPU recomendadas: no aplica GPU dedicada; el runtime MLX esta pensado para silicio unificado de Apple (serie M).
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el formato MLX no esta orientado a CUDA.
- Opciones de despliegue: mlx-lm (comandos mlx_lm.generate y mlx_lm.chat). No se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Contexto configurado: 32K tokens segun la tabla de recomendacion de hardware del autor.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-8bit | 4.022.468.096 | 32K | MLX safetensors 8-bit | Apache 2.0 | Fidelidad top-1 97,88% en WikiText-2 frente a BF16 |
| Xylolabs/Qwen3-4B-MLX-6bit | mismo base | 32K | MLX 6-bit | Apache 2.0 | 3,366 GB; top-1 97,16% en WikiText-2 |
| Xylolabs/Qwen3-4B-MLX-4bit | mismo base | 32K | MLX 4-bit | Apache 2.0 | 2,318 GB; top-1 89,18% en WikiText-2 |
| Qwen/Qwen3-4B | 4.022.468.096 | no disponible en la informacion | safetensors BF16 | Apache 2.0 | Referencia de calidad sin cuantizar |

La comparativa se limita a las variantes publicadas por el mismo autor y al modelo base, ya que la informacion disponible no incluye otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una perdida medible de calidad: divergencia KL de 0,001937 y acuerdo top-1 del 97,88% en WikiText-2 respecto a BF16, y 98,56% en el conjunto de chat.
- El modelo base Qwen3-4B puede presentar sesgos y alucinaciones; la model card de esta cuantizacion no documenta analisis de sesgo ni evaluaciones de seguridad.
- El modo de razonamiento esta activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explicitamente.
- Solo se documenta ejecucion en MLX sobre Apple silicon; no hay soporte declarado para CUDA, ROCm ni otros runtimes.
- Los idiomas soportados no estan documentados en la informacion disponible.
- La ventana de contexto de 32K aparece en la tabla de hardware del autor, no en una especificacion formal del modelo base en esta ficha.
- Licencia Apache 2.0, la misma del modelo base; se recomienda revisar el fichero NOTICE del repositorio para conocer los cambios introducidos por la cuantizacion.
- El repositorio tiene un uso muy bajo (97 descargas, 0 likes), por lo que no cuenta con validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
