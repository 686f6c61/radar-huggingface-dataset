# Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo multimodal Qwen3-VL-4B-Instruct, desarrollado originalmente por Alibaba Qwen y convertido por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX de Apple. El modelo acepta entrada imagen-texto y genera texto, por lo que cubre tareas de vision-lenguaje como descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de documentos.

La ficha corresponde a la variante de 8 bits, con un tamano de repositorio de 4,3 GB y una divergencia KL media de 0,002275 frente a la referencia en BF16 sobre WikiText-2, con un 98,22 % de acuerdo top-1. Es relevante para desarrolladores que quieran ejecutar un modelo vision-lenguaje de 4 mil millones de parametros en portatiles y equipos de sobremesa con Apple Silicon (desde 16 GB de memoria unificada) sin depender de GPU dedicadas.

La cuantizacion mantiene un contexto declarado de 32K tokens en los equipos listados en la model card, y la licencia Apache 2.0 facilita su uso comercial y su integracion en productos y pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (pesos cuantizados en MLX a 8 bits) |
| Parametros totales | 4B (segun nombre del modelo base Qwen/Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit MLX (existen variantes 6-bit, 4-bit y 3-bit del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx; tamano del repo 4,3 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-VL-4B-Instruct (commit ebb281ec). La arquitectura subyacente es la de Qwen3-VL, un transformer multimodal con capacidad image-text-to-text; la cuantizacion se ha realizado con las herramientas de MLX para Apple Silicon, produciendo pesos en formato MLX safetensors. El autor reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16: divergencia KL media de 0,002275 en WikiText-2, 0,001722 en chat y 0,003709 en prosa held-out, con acuerdos top-1 del 98,22 %, 98,20 % y 97,69 % respectivamente.

No se dispone de informacion sobre los datos de entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO), ni sobre innovaciones tecnicas especificas del proceso de cuantizacion mas alla de la propia conversion a MLX. La model card menciona una metodologia de evaluacion basada en KL y acuerdo top-1, y una variante "Tensorix" referenciada en el banner del autor, pero sin detalle tecnico en el texto disponible.

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline image-text-to-text).
- Conversacion multi-turno con contexto declarado de 32K tokens.
- Descripcion y analisis de imagenes, respuesta a preguntas visuales y extraccion de informacion de contenido visual.
- Capacidades de razonamiento y codigo heredadas del modelo base Qwen3-VL-4B-Instruct (no detalladas en la model card).
- Ejecucion nativa en Apple Silicon mediante MLX, con inferencia local y sin dependencia de GPU dedicada.
- Soporte de tool calling, agentes, modo thinking y capacidades multilingues: no disponible en la informacion proporcionada (corresponden al modelo base, pero no se detallan en esta ficha).

## Casos de uso

- Asistente visual local en macOS: ejecutar el modelo con `mlx_lm` en un MacBook Air o Mac mini de 16 GB para describir imagenes y responder preguntas sobre capturas o diagramas, sin enviar datos a servicios externos.
- Extraccion de datos de documentos: procesar capturas de facturas, recibos o formularios en un flujo local para devolver campos estructurados, aprovechando el contexto de 32K tokens para documentos de varias paginas.
- Accesibilidad en aplicaciones de escritorio: integrar un asistente que describa el contenido de imagenes al usuario en una app nativa de macOS usando MLX como backend.
- Prototipado de agentes visuales: desarrollar prototipos de agentes que combinen vision y texto en un entorno de desarrollo con Apple Silicon, con cuantizacion de 8 bits para mantener precision cercana a BF16 (98,22 % de acuerdo top-1 en WikiText-2).
- Analisis de imagenes en investigacion: ejecutar experimentos reproducibles en un equipo personal con un modelo de 4B de codigo abierto y licencia Apache 2.0, sin coste de alquiler de GPU.
- Revision de capturas en pipelines de QA: clasificar o resumir capturas de pantalla generadas en pruebas automatizadas de aplicaciones macOS mediante inferencia local.
- Despliegue educativo: ensenar conceptos de cuantizacion y modelos multimodales comparando las variantes de 8, 6, 4 y 3 bits del mismo autor con las metricas KL publicadas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks estandar de tareas como MMLU o HumanEval.

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 WikiText-2 | Chat KL | Top-1 chat | Held-out KL | Top-1 held-out | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,002275 | 98,22 % | 0,001722 | 98,20 % | 0,003709 | 97,69 % | - |
| Xylolabs MLX 6-bit | 3,437 | 0,003875 | 97,84 % | 0,002506 | 97,84 % | 0,002732 | 97,43 % | - |
| Xylolabs MLX 4-bit | 2,318 | 0,056242 | 88,06 % | 0,054782 | 89,84 % | 0,057289 | 88,00 % | - |
| Xylolabs MLX 3-bit | 2,061 | 0,102170 | 87,72 % | 0,095687 | 88,61 % | 0,080917 | 86,22 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, GSM8K, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: el autor indica que la variante de 8 bits (4,274 GB) cabe en equipos Apple Silicon desde 16 GB (MacBook Air, Mac mini) hasta 256 GB (Mac Studio Ultra), con contexto de 32K tokens en todos los casos.
- GPUs recomendadas: Apple Silicon exclusivamente; el formato MLX no esta pensado para NVIDIA A100, H100 ni RTX 4090.
- Consumer GPU: si cabe en equipos Apple Silicon de gama de entrada con 16 GB; no aplica a GPU de consumo NVIDIA con este formato.
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit --prompt "Hello"`, y la guia del Model Zoo del autor; vLLM, llama.cpp, Ollama o TGI no estan soportados para este formato segun la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit | 4B | 32K | Apache 2.0 | MLX safetensors, Apple Silicon | 4,274 GB; KL 0,002275 en WikiText-2 |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit | 4B | 32K (no confirmado en esta ficha) | Apache 2.0 | MLX safetensors, Apple Silicon | 3,437 GB; KL 0,003875 |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit | 4B | 32K (no confirmado en esta ficha) | Apache 2.0 | MLX safetensors, Apple Silicon | 2,318 GB; KL 0,056242; para equipos con poca memoria |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible | Apache 2.0 | Safetensors BF16, multiplataforma | Modelo base de referencia |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a modelos de otras familias (por ejemplo, modelos vision-lenguaje de 4B de otros autores).

## Limitaciones y advertencias

- Solo se ejecuta en Apple Silicon con MLX; no es compatible de forma directa con servidores NVIDIA ni con runtimes como vLLM, llama.cpp u Ollama.
- La cuantizacion de 8 bits introduce una divergencia pequena pero no nula frente a BF16 (KL 0,002275 en WikiText-2); para tareas sensibles a la precision conviene validar frente al modelo base.
- Los parametros de 4B y el contexto de 32K son los declarados en la model card; el recuento de parametros del repositorio no esta verificado.
- No se detallan idiomas soportados en la informacion disponible, por lo que no se puede garantizar un comportamiento multilingue especifico.
- No se publican evaluaciones de sesgos, alucinacion ni seguridad para esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene sus propios terminos, que conviene revisar.
- El repositorio tiene solo 291 descargas y 0 likes, por lo que la comunidad de usuarios y el soporte son reducidos.
- Riesgo de alucinacion inherente a los modelos de lenguaje y vision-lenguaje: no disponible como evaluacion especifica en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
