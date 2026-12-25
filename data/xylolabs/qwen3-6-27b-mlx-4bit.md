# Xylolabs/Qwen3.6-27B-MLX-4bit

## Resumen

Xylolabs/Qwen3.6-27B-MLX-4bit es una cuantizacion de 4 bits en formato MLX de Qwen/Qwen3.6-27B, el modelo multimodal de Qwen de 27.000 millones de parametros. La publica Xylolabs y esta pensada para ejecutarse en Apple Silicon mediante `mlx-lm` (0.32.2 o superior) y `oMLX` (>= 0.8.6rc1), lo que permite inferencia local de un modelo de 27B en equipos Mac con memoria unificada.

El repo ocupa 16,0 GB e incluye pesos solo de texto en MLX, mas un drafter MTP de decodificacion especulativa en 8 bits (`model-mtp.safetensors`, unos 500 MB). La cuantizacion no es uniforme: usa 6 bits en 20 proyecciones sensibles (`mlp.down_proj` en capas 0-7 y 56-63, y `self_attn.v_proj` en capas 3, 7, 59 y 63) y 4 bits en el resto, refinado con OBS/GPTQ. Frente al modelo BF16 de referencia mantiene un 93,56% de coincidencia top-1 en WikiText-2 y un 94,11% en texto held-out.

Es relevante porque, en el ecosistema Apple, existen pocas opciones de modelos de 27B en 4 bits con metricas de degradacion publicadas y con soporte de decodificacion especulativa. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5/Qwen3.6); esta publicacion contiene solo pesos de texto en formato MLX |
| Parametros totales | 27B (segun el nombre del modelo base Qwen/Qwen3.6-27B); no verificados en este repo |
| Parametros activos | no disponible (no consta que el modelo sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con 6 bits en 20 proyecciones sensibles; refinado con OBS/GPTQ. Existen variantes 3, 6 y 8 bits de Xylolabs |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye MTP drafter en 8 bits (`model-mtp.safetensors`) |
| Libreria | mlx-lm |
| Tamano del repo | 16,0 GB |
| Pipeline declarado | image-text-to-text (pero los pesos publicados son solo de texto) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer multimodal de 27.000 millones de parametros de la familia Qwen3.6. Xylolabs ha convertido los pesos a MLX y los ha cuantizado en dos niveles: 6 bits para las proyecciones `mlp.down_proj` de las capas 0-7 y 56-63 y `self_attn.v_proj` de las capas 3, 7, 59 y 63, y 4 bits para el resto. El refinamiento se hace con OBS/GPTQ, una tecnica de cuantizacion basada en compensacion de error de segundo orden.

La publicacion incluye un drafter MTP (multi-token prediction) en 8 bits, con 29 tensores `language_model.mtp.*` extraidos del commit `1cda14dd71`, que se usa para decodificacion especulativa en `oMLX`. El modelo base es el mismo sobre el que se han medido las metricas KL frente a BF16. No se dispone de datos sobre modos de entrenamiento (RLHF, DPO, composicion del dataset, numero de tokens). La model card indica que el modelo piensa por defecto, es decir, genera etiquetas think, y se puede desactivar con `enable_thinking: false`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think), desactivable via `--chat-template-config '{"enable_thinking": false}'`.
- Capacidades multimodales declaradas (pipeline image-text-to-text), aunque los pesos publicados en este repo son solo de texto.
- Decodificacion especulativa con drafter MTP en `oMLX >= 0.8.6rc1`.
- Compatibilidad con `mlx-lm` en Apple Silicon.
- Capacidades multilingues: no disponibles en la informacion.
- Soporte de tool calling y agentes: no disponible en la informacion.

## Casos de uso

- Asistente local en Mac: ejecutar un modelo de 27B en cuantizacion 4 bits con `mlx-lm.chat` para conversaciones privadas offline, aprovechando la memoria unificada de los Apple Silicon sin GPU dedicada.
- Pipelines de investigacion en Silicon: iterar sobre prompts y evaluaciones con `mlx_lm.generate` en equipos Mac, con 16 GB de pesos que caben en Mac Studio o MacBook Pro con 32 GB o mas.
- Codigo asistido en local: uso del modo de pensamiento para tareas de analisis y generacion de codigo, con la opcion de desactivarlo para respuestas directas en integraciones tipo autocompletado.
- Servidor de inferencia con `oMLX serve`: desplegar el modelo con decodificacion especulativa activada (MTP) para reducir latencia en cargas interactivas.
- Evaluacion y benchmarking comparativo: la publicacion de metricas KL y top-1 frente a BF16 permite medir el coste de cuantizar a 4 bits en modelos de 27B, util para investigacion sobre compresion.
- Prototipado de aplicaciones multimodales: aunque los pesos son solo de texto, el pipeline declarado es image-text-to-text, lo que sugiere compatibilidad con el modelo base completo en tareas de vision si se combina con los pesos originales.
- Experimentacion con decoding especulativo: el drafter MTP incluido permite probar tecnicas de prediccion de varios tokens en entornos de investigacion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo BF16 (WikiText-2: 80 chunks de 512 y texto held-out: 40 chunks de 512):

| Modelo | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (este) | 16,00 GB | 0,028544 | 93,56% | 0,036375 | 94,11% |
| Xylolabs MLX 8-bit | 29,08 GB | 0,002949 | 97,995% | 0,001016 | 98,559% |
| Xylolabs MLX 6-bit | 22,36 GB | 0,005205 | 97,564% | 0,003258 | 98,029% |
| Xylolabs MLX 3-bit | 13,90 GB | 0,081288 | 88,784% | 0,114786 | 88,716% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repo pesa 16,0 GB; se necesita al menos algo mas de 16 GB de memoria unificada para cargar los pesos, con margen para KV cache y activaciones segun la longitud de contexto (el contexto maximo no esta disponible).
- GPU: unicamente Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) por requerir MLX. No se emplea CUDA.
- Cabe en equipos consumer: si, en Mac con 24 GB o mas de memoria unificada; en 16 GB es muy justo y puede no caber con contexto util.
- Opciones de despliegue: `mlx-lm` (0.32.2 para arriba) y `oMLX` (>= 0.8.6rc1) con decodificacion especulativa MTP. No hay soporte nativo de vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | top-1 WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Qwen3.6-27B MLX 4-bit | 27B | MLX 4-bit | 16,00 GB | 93,56% | Apache 2.0 | Si |
| Xylolabs Qwen3.6-27B MLX 8-bit | 27B | MLX 8-bit | 29,08 GB | 97,995% | Apache 2.0 | Si |
| Xylolabs Qwen3.6-27B MLX 3-bit | 27B | MLX 3-bit | 13,90 GB | 88,784% | Apache 2.0 | Si |
| Qwen/Qwen3.6-27B (BF16) | 27B | safetensors BF16 | no disponible | referencia | Apache 2.0 | Si |

No se han identificado en la informacion disponible otras alternativas de modelos de 27B en 4 bits para MLX.

## Limitaciones y advertencias

- Cuantizacion con perdida: 6,44% de perdida de coincidencia top-1 frente a BF16 en WikiText-2 y 5,89% en held-out; la KL no es despreciable (0,028 y 0,036). Para tareas que dependan de exactitud numerica o de razonamiento largo podria notarse.
- Solo texto en esta publicacion: aunque el pipeline declarado es image-text-to-text, la model card aclara que son pesos solo de texto; no se deben esperar capacidades de vision con estos archivos.
- Dependencia de Apple Silicon: inutilizable en CUDA o en hardware x86 sin soporte MLX.
- Alucinacion: como cualquier modelo de lenguaje, existe riesgo; no hay datos publicados sobre tasas de alucinacion.
- Sesgos: no disponibles en la informacion proporcionada.
- Idiomas soportados no disponibles; no es seguro asumir un multilingue amplio mas alla del modelo base.
- El recuento de parametros no esta verificado y no se debe inferir tamano de VRAM a partir de el; el unico dato fiable es el tamano del repo (16,0 GB).
- Licencia Apache 2.0 con `NOTICE` adicional; revisar el archivo `NOTICE` antes de redistribuir.
- El modelo piensa por defecto: en produccion conviene configurar `enable_thinking: false` si no se quiere pagar el coste de generacion de etiquetas think.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3.6-27b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: ./BENCHMARKS.md dentro del repo
