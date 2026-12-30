# Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal Qwen3-VL-8B-Instruct, publicado por Xylolabs y orientado a la ejecucion de inferencia sobre Apple Silicon mediante la libreria `mlx-lm`. El modelo original lo desarrolla Qwen (Alibaba), y esta variante resuelve el problema de ejecutar un modelo imagen-texto de 8.000 millones de parametros con una perdida minima de calidad respecto al BF16 original: los pesos ocupan 8,703 GB y alcanzan un 98,2 % de coincidencia Top-1 con el modelo sin cuantizar, con una divergencia KL media de 0,0017 sobre WikiText-2, chat y texto de validacion.

Es relevante ahora porque el ecosistema MLX ha madurado lo suficiente para servir modelos de vision-lenguaje en portatiles Apple sin GPU dedicada, y esta ficha aporta la variante de mayor fidelidad numerica de la familia publicada por el mismo autor (3, 4, 6 y 8 bits). El repo ocupa 8,7 GB, usa la licencia Apache 2.0 del modelo base y esta pensado para pipelines `image-text-to-text` conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-lenguaje); arquitectura interna detallada no disponible en la informacion proporcionada |
| Parametros totales | 8B (segun el identificador del modelo base Qwen3-VL-8B-Instruct; recuento no verificado) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; el autor recomienda 8K en Mac de 16 GB y 32K en Mac de 24 GB |
| Tipos de cuantizacion | 8 bits (MLX); el mismo autor publica variantes de 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 8 bits del checkpoint Qwen3-VL-8B-Instruct de Qwen, convertida al formato de pesos MLX para su uso con `mlx-lm`. El pipeline declarado es `image-text-to-text`, es decir, recibe imagenes y texto y genera texto. La model card no documenta detalles del entrenamiento original (numero de tokens, composicion del dataset, etapas de RLHF o DPO) ni innovaciones de arquitectura mas alla de la propia familia Qwen3-VL.

La innovacion destacable de esta publicacion concreta es el metodo de cuantizacion: el autor compara cuatro niveles de bits frente al modelo BF16 midiendo divergencia KL media y coincidencia Top-1 en WikiText-2, chat y texto de validacion. La variante de 8 bits es la mas fiel (KL 0,0017, Top-1 98,2 %) y las de 3 y 4 bits se mantienen por debajo de 4,5 bits por peso. No se detalla en la informacion disponible si la cuantizacion es GPTQ, AWQ o propia, aunque el repo referenciado por el autor (`XylolabsInc/tensix-bfp-gptq`) sugiere una variante de GPTQ.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) con pipeline conversacional.
- Razonamiento multimodal: descripcion de imagenes, preguntas y respuestas sobre contenido visual, extraccion de informacion de capturas o documentos.
- Conversacion multi-turno con historial de contexto (ventana efectiva recomendada de 8K a 32K tokens segun memoria).
- Soporte de cuantizacion de 8 bits con fidelidad del 98,2 % Top-1 respecto a BF16.
- Ejecucion nativa en Apple Silicon via `mlx-lm`.
- Capacidades de tool calling, agentes, thinking mode, audio o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio en Mac: ejecutar un modelo vision-lenguaje de 8B en un Mac de 16 GB con contexto de 8K para responder preguntas sobre imagenes del portapapeles o capturas de pantalla, sin depender de la nube.
- Analisis de documentos y capturas: extraer texto, tablas o campos estructurados de imagenes de facturas, formularios o tickets en un pipeline local sobre Apple Silicon.
- Prototipado de agentes multimodales: usar el modelo como cerebro de un agente que interpreta capturas de interfaz para automatizar tareas de escritorio, aprovechando el soporte conversacional y la ventana de contexto recomendada de 8K-32K.
- Evaluacion comparativa de cuantizaciones: servir como referencia de alta fidelidad (98,2 % Top-1) frente a las variantes de 3, 4 y 6 bits del mismo autor para medir el impacto de la cuantizacion en tareas reales.
- Asistencia a accesibilidad: describir imagenes o leer contenido visual en tiempo real en un portatil Apple con 16 GB de memoria unificada.
- Clasificacion y etiquetado de imagenes en lotes: procesar colecciones de imagenes con prompts conversacionales para generar descripciones o metadatos, ejecutandose integramente en local.
- Desarrollo con agentes de codigo: el autor ofrece un prompt listo para que un agente de codigo levante el modelo en `mlx-lm` siguiendo la guia "Slowstart for humans".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card publica exclusivamente metricas de fidelidad de cuantizacion frente a BF16:

| Pesos | Tamano (GB) | KL media | Top-1 media |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,315 | 0,0758 | 88,5 % |
| Xylolabs MLX 4-bit | 4,717 | 0,0224 | 93,3 % |
| Xylolabs MLX 6-bit | 7,086 | 0,0020 | 97,9 % |
| Xylolabs MLX 8-bit | 8,703 | 0,0017 | 98,2 % |

La KL mide la divergencia respecto a BF16 sobre WikiText-2, chat y texto de validacion (menor es mejor); Top-1 indica la frecuencia con la que ambos modelos eligen el mismo token.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 8,703 GB; el autor recomienda 16 GB en Mac para contexto de 8K y 24 GB para contexto de 32K.
- GPU recomendadas: Apple Silicon con memoria unificada de 16 GB o superior (macOS con soporte MLX). No hay datos de rendimiento para GPU NVIDIA o AMD en la informacion disponible.
- Cabe en equipos consumer: si, en Mac de 16 GB o mas; no hay datos sobre GPUs consumer NVIDIA.
- Opciones de despliegue: `mlx-lm` (unica libreria declarada); no se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Instalacion: `pip install -U mlx-lm` y `mlx_lm.generate --model Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit --prompt "Hello"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit (este) | 8B | 8K-32K recomendado segun memoria | KL 0,0017 / Top-1 98,2 % vs BF16 | Apache 2.0 | Hugging Face, `mlx-lm` |
| Xylolabs MLX 6-bit | 8B | 8K-32K recomendado | KL 0,0020 / Top-1 97,9 % | Apache 2.0 | Hugging Face, `mlx-lm` |
| Xylolabs MLX 4-bit | 8B | 8K-32K recomendado | KL 0,0224 / Top-1 93,3 % | Apache 2.0 | Hugging Face, `mlx-lm` |
| Qwen/Qwen3-VL-8B-Instruct (BF16) | 8B | No disponible | Referencia (BF16) | Apache 2.0 | Hugging Face |
| Otros modelos comparables de 8B multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa dentro de la familia del mismo autor esta documentada en la model card; frente a otros modelos multimodales de 8B no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de Apple Silicon: los pesos estan en formato MLX y requieren `mlx-lm`, por lo que no son directamente utilizables en GPU NVIDIA/AMD ni en stacks como vLLM o llama.cpp.
- Perfil de riesgo de alucinacion del modelo base Qwen3-VL-8B-Instruct no documentado en la informacion disponible; como cualquier modelo generativo multimodal, puede inventar detalles de imagenes.
- Idiomas soportados no explicitados en la model card; no asumir cobertura multilingue concreta.
- El recuento de parametros y el tamano de los pesos no estan verificados; la informacion del repo advierte de no inferir el tamano a partir del recuento de parametros.
- La cuantizacion de 8 bits conserva el 98,2 % de coincidencia Top-1 con BF16, pero existe una divergencia KL de 0,0017: para tareas sensibles conviene validar contra el BF16 original.
- Contexto efectivo limitado por la memoria disponible: 8K en Mac de 16 GB, 32K en Mac de 24 GB, segun recomendacion del autor.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base Qwen3-VL-8B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
