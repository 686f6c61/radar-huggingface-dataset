# Xylolabs/Qwen3.5-9B-Base-MLX-4bit

## Resumen

Qwen3.5-9B-Base-MLX-4bit es una cuantizacion a 4 bits del modelo base Qwen/Qwen3.5-9B-Base de Qwen, publicada por Xylolabs en formato MLX para su ejecucion en Apple Silicon. El modelo original es un modelo multimodal de tipo image-text-to-text (etiquetado como base-model, sin ajuste instruct/chat) con 9B de parametros, y esta variante reduce el peso del repositorio a 5,3 GB mediante cuantizacion de 4 bits.

El interes de esta publicacion radica en que ofrece pesos listos para `mlx-lm` y `oMLX` con metricas de degradacion por cuantizacion publicadas (KL divergence y top-1 agreement frente a la referencia BF16), lo que permite evaluar el compromiso entre tamano y fidelidad antes de desplegar. Ademas, el repositorio incluye un drafter MTP de 8 bits (290 MB) para decodificacion especulativa en versiones recientes de oMLX.

La relevancia actual es practica: permite ejecutar un modelo de 9B con contexto declarado de 32K en equipos Apple Silicon con memoria unificada, sin GPU dedicada, y con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5, familia qwen3_5; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de recomendacion por hardware de la model card) |
| Tipos de cuantizacion | 4-bit (esta variante); el autor publica tambien 8-bit MLX y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), mas `model-mtp.safetensors` de 290 MB para el drafter MTP |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen/Qwen3.5-9B-Base (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO). Lo unico confirmado es que se trata de un modelo base (no ajustado para instrucciones) de la familia Qwen3.5, con pipeline image-text-to-text, lo que indica soporte multimodal de entrada de imagen y texto.

La innovacion tecnica documentada en esta publicacion es la cuantizacion a 4 bits en formato MLX con evaluacion de fidelidad frente a BF16: KL divergence de 0,024769 y top-1 agreement del 91,32% en WikiText-2, y KL de 0,030472 con top-1 del 91,36% en un conjunto held-out. El repositorio incluye tambien un drafter MTP de 8 bits (29 tensores `language_model.mtp.*`) para decodificacion especulativa en oMLX >= 0.8.6rc1, que acelera la generacion a costa de 290 MB adicionales.

## Capacidades

- Generacion de texto autoregresiva en modo base (continuacion de prompt), no ajustado para seguir instrucciones.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Contexto de hasta 32K tokens segun la model card.
- Decodificacion especulativa mediante drafter MTP opcional en oMLX.
- Ejecucion nativa en Apple Silicon via MLX y `mlx-lm`.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Experimentacion local en Apple Silicon: ejecutar un modelo de 9B cuantizado a 4 bits (5,3 GB) en Mac con memoria unificada mediante `mlx-lm generate`, sin necesidad de GPU dedicada ni servidor remoto.
- Evaluacion de cuantizacion: usar las metricas KL y top-1 publicadas para decidir entre la variante 4-bit (5,33 GB), la 8-bit (9,80 GB) o la GGUF Q4_K_M (5,78 GB) segun el presupuesto de memoria y la fidelidad requerida.
- Base para fine-tuning o ajuste posterior: al ser un modelo base con licencia Apache-2.0, sirve como punto de partida para tareas especificas antes de cuantizar o desplegar.
- Prototipado de pipelines multimodal imagen-texto: el pipeline declarado permite probar extraccion de informacion de imagenes combinada con texto en entornos de desarrollo locales.
- Generacion asistida con decodificacion especulativa: activar `mtp_enabled = true` en oMLX para reducir latencia en tareas de continuacion de texto largo dentro del contexto de 32K.
- Integracion en herramientas de desarrollo para Mac: usar el modelo como backend local en editores o scripts que consuman la API de `mlx-lm` para autocompletado o generacion de texto tecnico.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia BF16 publicadas por el autor (WikiText-2 y conjunto held-out):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,33 GB | 0,024769 | 91,32% | 0,030472 | 91,36% |
| Xylolabs MLX 8-bit | 9,804510 GB | 0,000773 | 97,853% | 0,000771 | 98,147% |
| Xylolabs Q4_K_M (GGUF) | 5,780091 GB | 0,024531 | 92,309% | 0,027924 | 92,255% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores miden fidelidad de la cuantizacion respecto al modelo BF16, no calidad absoluta en tareas.

## Requisitos de hardware

- VRAM/memoria estimada: 5,3 GB de pesos para la variante 4-bit; el repo ocupa 5,3 GB en disco. La model card recomienda Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada para contexto de 32K.
- GPU recomendadas: no se mencionan GPU dedicadas; el formato MLX esta orientado a Apple Silicon (chips de la serie M).
- Cabe en consumer GPU: no aplica directamente, al ser pesos MLX para Apple Silicon; para GPU NVIDIA/AMD habria que usar la variante GGUF Q4_K_M del mismo autor.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX` (`omlx serve`) con soporte de MTP especulativo en versiones >= 0.8.6rc1, y `hf download` para descarga local.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base MLX 4-bit | 9B (base) | 32K | MLX safetensors, 5,33 GB | Apache-2.0 | Top-1 91,32% vs BF16 |
| Xylolabs Qwen3.5-9B-Base MLX 8-bit | 9B (base) | 32K | MLX safetensors, 9,80 GB | Apache-2.0 | Top-1 97,853% vs BF16 |
| Xylolabs Qwen3.5-9B-Base GGUF Q4_K_M | 9B (base) | 32K | GGUF, 5,78 GB | Apache-2.0 | Top-1 92,309% vs BF16 |
| Qwen/Qwen3.5-9B-Base | 9B (base) | 32K | safetensors originales | Apache-2.0 | Referencia BF16 |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado para instrucciones: no se debe esperar comportamiento de chat ni seguimiento fiable de ordenes sin fine-tuning o prompting adecuado.
- La cuantizacion a 4 bits introduce degradacion medible: top-1 agreement del 91,32% frente a BF16, con KL de 0,024769; para tareas sensibles a fidelidad, la variante 8-bit reduce el KL a 0,000773.
- El contexto maximo documentado es de 32K; no hay informacion sobre comportamiento mas alla de esa ventana.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion proporcionada; al ser un modelo base, el riesgo de continuaciones factualmente incorrectas es inherente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo base Qwen/Qwen3.5-9B-Base; los cambios de la cuantizacion se listan en `NOTICE`.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El drafter MTP requiere oMLX >= 0.8.6rc1 y anade 290 MB; sin esa version no se aprovecha la decodificacion especulativa.
- Despliegue limitado a Apple Silicon en formato MLX; para otros entornos hay que recurrir a la variante GGUF del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
