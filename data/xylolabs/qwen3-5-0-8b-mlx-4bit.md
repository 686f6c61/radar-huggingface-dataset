# Xylolabs/Qwen3.5-0.8B-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-0.8B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por Xylolabs. El modelo base pertenece a la familia Qwen3.5 y esta etiquetado en Hugging Face con el pipeline `image-text-to-text`, lo que indica que acepta imagenes y texto como entrada y genera texto como salida. La cuantizacion emplea OBS/GPTQ y conserva la torre de vision en BF16.

El repositorio ocupa 0,7 GB y esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX (`mlx_lm` y `oMLX`). Incluye un drafter MTP de 8 bits (`model-mtp.safetensors`, 24 MB) para decodificacion especulativa en `oMLX >= 0.8.6rc1`. La licencia es Apache 2.0, compatible con uso comercial.

Su relevancia actual radica en ofrecer una variante muy compacta (0,65 GB) de un modelo multimodal pequeno, con datos de fidelidad frente a la referencia BF16 medidos en KL y top-1 agreement, lo que facilita su despliegue en portatiles Apple y dispositivos con memoria unificada limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5); torre de vision en BF16; cuantizacion OBS/GPTQ |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); variantes hermanas 6-bit y 8-bit publicadas por el mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); drafter MTP adicional en `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen/Qwen3.5-0.8B (commit `2fc06364`), un modelo multimodal de tipo image-text-to-text. La cuantizacion se realiza con OBS/GPTQ en 4 bits para los pesos del modelo de lenguaje, manteniendo la torre de vision en BF16 para preservar la calidad de la entrada visual. El repositorio incluye un drafter MTP (multi-token prediction) de 8 bits con 29 tensores `language_model.mtp.*`, destinado a decodificacion especulativa.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla la arquitectura interna del modelo base (atencion, capas, dimensiones). La fidelidad de la cuantizacion se evalua frente a la referencia BF16 mediante divergencia KL y agreement top-1 en WikiText-2, chat y un conjunto held-out, con resultados de 0,063234 de KL y 84,86 % de top-1 en WikiText-2 para la variante de 4 bits.

## Capacidades

- Generacion de texto conversacional a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Procesamiento de imagenes mediante la torre de vision conservada en BF16.
- Decodificacion especulativa mediante el drafter MTP incluido, activable con `mtp_enabled = true` en `oMLX >= 0.8.6rc1`.
- Ejecucion nativa en Apple Silicon a traves de MLX (`mlx_lm.generate`).
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes y multilingues: no disponibles en la informacion proporcionada (dependen del modelo base Qwen/Qwen3.5-0.8B, cuya model card no se incluye).

## Casos de uso

- Inferencia local en portatiles Apple Silicon: el peso de 0,65 GB permite cargar el modelo en memoria unificada de equipos con 8 GB o menos, ejecutando `mlx_lm.generate` sin GPU dedicada.
- Aplicaciones de vision-lenguaje en el borde: descripcion de imagenes, respuesta a preguntas sobre capturas o documentos escaneados en un dispositivo local, aprovechando el pipeline image-text-to-text.
- Prototipado rapido de asistentes conversacionales multimodales: al ser una cuantizacion de 4 bits con 0,7 GB de repo, permite iterar sobre prompts y flujos conversacionales con tiempos de carga bajos.
- Decodificacion especulativa en produccion local: con el drafter MTP de 8 bits y `oMLX >= 0.8.6rc1`, se puede reducir la latencia por token en tareas de generacion larga.
- Evaluacion comparativa de cuantizaciones: el autor publica variantes de 4, 6 y 8 bits con metricas KL y top-1, lo que permite elegir el compromiso tamano-calidad en funcion de la memoria disponible.
- Integracion en pipelines de investigacion sobre cuantizacion: los datos de fidelidad frente a BF16 (KL 0,063234 en WikiText-2) sirven como referencia para estudiar el impacto de OBS/GPTQ en modelos multimodales pequenos.

## Benchmarks y rendimiento

Datos de fidelidad frente a la referencia BF16 publicados por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0,65 GB | 0,063234 | 84,86 % | 0,082466 | 84,34 % | 0,076741 | 84,17 % | 6/7 |
| Xylolabs MLX 6-bit | 0,84 GB | 0,004391 | 96,00 % | 0,005776 | 95,62 % | 0,005256 | 95,62 % | 6/7 |
| Xylolabs MLX 8-bit | 1,02 GB | 0,001132 | 97,99 % | 0,001239 | 98,09 % | 0,001217 | 97,89 % | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores miden fidelidad de la cuantizacion respecto al modelo BF16, no capacidad absoluta.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 0,65 GB de pesos en 4 bits, mas overhead de activaciones y KV cache; el repo completo ocupa 0,7 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no esta pensado para CUDA.
- Cabe en consumer GPU: si, en equipos Apple con memoria unificada de 8 GB o superior; no aplica a GPUs NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: `mlx_lm.generate`, `mlx-lm`, `oMLX >= 0.8.6rc1` (con soporte de drafter MTP), descarga via `hf download`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | No disponible (base 0,8B) | No disponible | MLX safetensors 4-bit | Apache 2.0 | 0,65 GB; KL 0,063234 en WikiText-2 |
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | No disponible (base 0,8B) | No disponible | MLX safetensors 6-bit | Apache 2.0 | 0,84 GB; KL 0,004391 |
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | No disponible (base 0,8B) | No disponible | MLX safetensors 8-bit | Apache 2.0 | 1,02 GB; KL 0,001132 |
| Qwen/Qwen3.5-0.8B (base) | No disponible | No disponible | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce perdida de fidelidad notable frente a BF16: KL de 0,063234 y top-1 de 84,86 % en WikiText-2, frente a 0,001132 y 97,99 % en la variante de 8 bits.
- El formato MLX solo es ejecutable en Apple Silicon; no es compatible con vLLM, TGI, llama.cpp ni GPUs NVIDIA sin conversion adicional.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano ni la VRAM a partir de el.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; deben consultarse en la model card del modelo base Qwen/Qwen3.5-0.8B.
- La decodificacion especulativa con el drafter MTP requiere `oMLX >= 0.8.6rc1`, una version release candidate; en versiones estables puede no estar disponible.
- El pipeline image-text-to-text depende de la torre de vision en BF16; el rendimiento en tareas visuales no se ha medido en los benchmarks publicados.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen/Qwen3.5-0.8B.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit/blob/main/BENCHMARKS.md
