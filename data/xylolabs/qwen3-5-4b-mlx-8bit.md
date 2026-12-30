# Xylolabs/Qwen3.5-4B-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-4B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal Qwen3.5-4B, publicado por Xylolabs (repositorio XylolabsInc/tensix-bfp-gptq) el 1 de diciembre de 2026 y actualizado el 30 de diciembre de 2026. El pipeline declarado es `image-text-to-text`, por lo que el modelo base cubre entrada de imagen y texto y generación de texto conversacional, aunque la ficha del cuantizador no detalla la arquitectura interna ni el codificador de visión.

El problema que resuelve es ejecutar un modelo de la familia Qwen3.5 con 4.000 millones de parámetros nominales en Apple Silicon mediante MLX y `mlx-lm`, manteniendo una fidelidad muy alta frente a la referencia en BF16: 0,00183 de KL en WikiText-2 con un 97,71% de coincidencia top-1, y 0,00096 de KL con un 98,19% de top-1 en el conjunto held-out. El repositorio pesa 4,6 GB y el propio autor recomienda esta variante de 8 bits para equipos Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada, con una ventana de contexto declarada de 32K en esa tabla de hardware.

Su relevancia actual reside en la combinación de licencia Apache 2.0 (heredada de Qwen/Qwen3.5-4B), soporte de modo pensamiento activado por defecto y decodificación especulativa MTP añadida el 20 de diciembre de 2026 con un drafter de 140 MB y 29 tensores `language_model.mtp.*`. El número de descargas en el momento de la consulta es 433 y no tiene likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; pipeline declarado image-text-to-text) |
| Parametros totales | 4B nominales segun el nombre del modelo base (recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de recomendacion de hardware del autor) |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica ademas variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (misma que Qwen/Qwen3.5-4B; cambios listados en NOTICE) |
| Formato de pesos | safetensors para MLX (`model-mtp.safetensors` adicional de 140 MB para el drafter MTP) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: no se especifica si es un transformer denso, hibrido o MoE, ni el numero de capas, cabezas de atencion o dimension de embedding. Lo que si se conoce es que el modelo base Qwen/Qwen3.5-4B es multimodal (etiqueta `image-text-to-text`) y que el cuantizador conserva la topologia del original, aplicando cuantizacion de 8 bits en formato MLX para ejecucion nativa en Apple Silicon. Tampoco se detallan los datos de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de esta variante es doble. Por un lado, el autor publica una evaluacion de fidelidad frente a la referencia BF16 con metricas de divergencia KL y coincidencia top-1 sobre WikiText-2 y un conjunto held-out, que permite elegir el nivel de cuantizacion en funcion del presupuesto de memoria: el salto de calidad entre 4 bits (KL 0,03632, top-1 89,99%) y 6 bits (KL 0,00267, top-1 97,22%) es notable, mientras que 8 bits (KL 0,00183, top-1 97,71%) se aproxima al techo practico. Por otro, se ha añadido un drafter MTP (multi-token prediction) de 140 MB con 29 tensores `language_model.mtp.*` extraidos del commit `851bf6e806`, habilitable con `mtp_enabled = true` en `oMLX >= 0.8.6rc1` para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato chat mediante `mlx_lm.chat`.
- Entrada multimodal de imagen y texto (`image-text-to-text`), segun el pipeline declarado.
- Modo pensamiento activado por defecto, desactivable con `--chat-template-config '{"enable_thinking": false}'`.
- Decodificacion especulativa MTP opcional en `oMLX >= 0.8.6rc1` mediante `mtp_enabled = true`.
- Ejecucion nativa en Apple Silicon mediante MLX y la libreria `mlx-lm`.
- Capacidades de agentes de codigo: la model card incluye un prompt listo para que un agente de programacion ejecute el modelo con `mlx-lm`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado local en Apple Silicon: un desarrollador con un Mac de memoria unificada instala `mlx-lm`, descarga el repo de 4,6 GB y ejecuta `mlx_lm.generate` o `mlx_lm.chat`. Es adecuado porque la cuantizacion de 8 bits mantiene un 97,71% de top-1 frente a BF16 y no requiere GPU dedicada.
- Asistentes conversacionales con contexto medio: el modelo declara 32K de contexto, suficiente para conversaciones multi-turno con historial extenso y documentos de entrada de tamaño moderado en una sola ventana.
- Analisis de imagenes con pregunta-respuesta: al estar etiquetado como `image-text-to-text`, puede alimentarse con pares imagen-texto para describir, resumir o interrogar contenido visual en aplicaciones de escritorio locales.
- Automatizacion de agentes de codigo: la model card suministra un prompt para que un agente de programacion ejecute el modelo con `mlx-lm`, lo que encaja en flujos de trabajo donde un agente orquesta la ejecucion local del modelo.
- Servicio con `oMLX serve`: el comando `omlx serve --model-dir ./models` levanta el modelo como servidor local, util para integrarlo en herramientas propias que consuman una API local en vez de la nube.
- Generacion con razonamiento controlado: el modo pensamiento por defecto permite tareas que se benefician de una cadena de razonamiento, mientras que desactivarlo con `enable_thinking: false` reduce latencia en tareas directas.
- Evaluacion de niveles de cuantizacion: dado que el autor publica las variantes de 3, 4, 6 y 8 bits con metricas de KL y top-1, el repositorio sirve como caso de estudio para ingenieros que necesitan calibrar precision frente a memoria.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a una referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (esta ficha) | 4,61 GB | 0,00183 | 97,71% | 0,00096 | 98,19% |
| Xylolabs MLX 6-bit | 3,72 GB | 0,00267 | 97,22% | 0,00206 | 97,76% |
| Xylolabs MLX 4-bit | 2,56 GB | 0,03632 | 89,99% | 0,04119 | 90,05% |
| Xylolabs MLX 3-bit | 2,39 GB | 0,09575 | 85,72% | 0,09767 | 85,25% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente (memoria unificada): 4,6 GB de pesos en 8 bits; el repo ocupa 4,6 GB en disco. Con sobrecarga de contexto, cache KV y drafter MTP (140 MB) hay que añadir margen adicional.
- GPU recomendadas segun el autor: Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada, con esta variante de 8 bits y 32K de contexto.
- Compatibilidad con GPU de consumo: no es un formato CUDA; los pesos MLX estan pensados para Apple Silicon, por lo que no se recomienda usarlos directamente en RTX 4090 u otras GPU NVIDIA.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`), y `oMLX >= 0.8.6rc1` con `omlx serve --model-dir ./models` para servir el modelo y activar `mtp_enabled = true`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Precision frente a BF16 |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4B nominales | 32K | MLX safetensors, 8 bits | Apache 2.0 | WikiText-2 KL 0,00183, top-1 97,71% |
| Xylolabs/Qwen3.5-4B-MLX-6bit | 4B nominales | no disponible | MLX safetensors, 6 bits | Apache 2.0 | WikiText-2 KL 0,00267, top-1 97,22% |
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B nominales | no disponible | MLX safetensors, 4 bits | Apache 2.0 | WikiText-2 KL 0,03632, top-1 89,99% |
| Qwen/Qwen3.5-4B (base) | 4B nominales | no disponible | no disponible | Apache 2.0 | referencia BF16 |

No se dispone de datos de otros cuantizadores de terceros ni de modelos comparables de otros autores para esta ficha.

## Limitaciones y advertencias

- Los pesos son exclusivamente compatibles con MLX: no pueden cargarse directamente en vLLM, llama.cpp, Ollama o TGI.
- La cuantizacion de 8 bits introduce una divergencia no nula frente a BF16 (KL de 0,00183 en WikiText-2), inferior a la de los formatos de 4 y 3 bits pero no exacta.
- El modo pensamiento viene activado por defecto, lo que incrementa latencia y consumo de tokens en tareas simples si no se desactiva explicitamente.
- La decodificacion especulativa MTP requiere `oMLX >= 0.8.6rc1`, una version candidata; en versiones previas hay que servir sin el drafter.
- No se especifican idiomas soportados, por lo que no se puede garantizar calidad en castellano u otras lenguas sin evaluacion previa.
- No hay resultados de benchmarks de tareas publicados; el 97,71% de top-1 mide fidelidad de aproximacion, no capacidad resolutiva.
- El recuento de parametros asociado al alcance de Hugging Face no esta verificado; no deben inferirse tamanos exactos de pesos ni requisitos de VRAM a partir de el.
- El modelo base Qwen3.5-4B esta expresamente marcado como `base_model:quantized`; el autor no publica una evaluacion independiente, por lo que el riesgo de alucinacion heredado del modelo base no esta cuantificado aqui.
- La licencia es Apache 2.0 con los cambios del cuantizador documentados en NOTICE; conviene leer ese archivo antes de redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de metricas: `accuracy-by-size.csv` dentro del repositorio
- Benchmarks completos: `BENCHMARKS.md` dentro del repositorio
