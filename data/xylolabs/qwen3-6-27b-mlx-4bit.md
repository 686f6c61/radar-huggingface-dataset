# Xylolabs/Qwen3.6-27B-MLX-4bit

## Resumen

Xylolabs/Qwen3.6-27B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen3.6-27B de Qwen, publicada por Xylolabs para su uso con las librerias `mlx-lm` y `oMLX` en hardware Apple Silicon. El repositorio contiene pesos en safetensors en formato MLX, con un total de 16,0 GB, y una mezcla de precisiones: 6 bits en 20 proyecciones sensibles (`mlp.down_proj` en las capas 0-7 y 56-63, y `self_attn.v_proj` en las capas 3, 7, 59 y 63) y 4 bits en el resto, refinada con tecnicas OBS/GPTQ.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27.000 millones de parametros en equipos Apple con memoria unificada, manteniendo una fidelidad alta respecto al modelo BF16 original: 93,56 % de coincidencia top-1 en WikiText-2 y 94,11 % en texto reservado, con divergencias KL de 0,0285 y 0,0364 respectivamente. Ademas, incluye un drafter MTP de 8 bits (`model-mtp.safetensors`, 500 MB) para decodificacion especulativa en `oMLX >= 0.8.6rc1`.

El modelo base es multimodal (etiqueta `image-text-to-text`), pero esta publicacion contiene unicamente los pesos de texto en MLX. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.6, segun modelo base); cuantizacion MLX con mezcla 4/6 bits y refinado OBS/GPTQ |
| Parametros totales | 27B (segun nombre del modelo base); recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (mayoria) y 6 bits (20 proyecciones sensibles); drafter MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), mas `model-mtp.safetensors` (8 bits, 500 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer de 27.000 millones de parametros desarrollado por Qwen. Esta publicacion no entrena el modelo desde cero, sino que convierte los pesos originales a formato MLX y los cuantiza. La cuantizacion emplea una estrategia mixta: 6 bits en 20 proyecciones consideradas sensibles (`mlp.down_proj` en las capas 0-7 y 56-63, y `self_attn.v_proj` en las capas 3, 7, 59 y 63) y 4 bits en el resto, con refinado mediante OBS/GPTQ para minimizar la perdida de calidad.

La model card no proporciona detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. Como innovacion destacable, el repositorio incluye un drafter MTP (multi-token prediction) de 8 bits con 29 tensores `language_model.mtp.*`, que habilita decodificacion especulativa en `oMLX >= 0.8.6rc1` para reducir la latencia de generacion.

## Capacidades

- Generacion de texto conversacional en formato chat, con modo de razonamiento activado por defecto (etiquetas think) y posibilidad de desactivarlo mediante `--chat-template-config '{"enable_thinking": false}'`.
- Razonamiento multi-paso mediante el modo thinking integrado.
- Capacidades multimodales declaradas en el pipeline (`image-text-to-text`), aunque esta publicacion contiene unicamente pesos de texto.
- Soporte de decodificacion especulativa mediante drafter MTP en `oMLX`.
- Compatibilidad con `mlx-lm` (version 0.32.2) y `oMLX` (version >= 0.8.6rc1).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo cabe en 16,0 GB de memoria unificada, por lo que puede ejecutarse en equipos con 24 GB o mas de RAM unificada usando `mlx-lm` u `oMLX`, sin necesidad de GPU dedicada.
- Asistente conversacional de escritorio: con `mlx_lm.chat` se puede desplegar un chatbot local con modo thinking para tareas de analisis y razonamiento, manteniendo los datos en el dispositivo.
- Generacion de texto con baja latencia mediante decodificacion especulativa: activando `mtp_enabled = true` en `oMLX`, el drafter MTP de 8 bits acelera la generacion en tareas de completado y resumen.
- Prototipado de aplicaciones de IA en macOS: desarrolladores que quieran integrar un LLM de 27B en aplicaciones nativas de Apple pueden usar los pesos MLX directamente con la API de `mlx-lm`.
- Evaluacion comparativa de cuantizaciones: el repositorio publica datos de fidelidad (KL y top-1) frente a BF16 y frente a las variantes de 3, 6 y 8 bits, lo que permite elegir el equilibrio entre tamano y calidad en funcion de la memoria disponible.
- Investigacion sobre cuantizacion mixta: la estrategia de 6 bits en proyecciones sensibles y 4 bits en el resto, con refinado OBS/GPTQ, sirve como referencia reproducible para estudios de compresion de modelos.
- Despliegue en entornos con restricciones de memoria: con 16,0 GB de pesos, es adecuado para servidores o estaciones de trabajo con memoria unificada limitada donde un modelo BF16 de 27B no cabria.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al mismo modelo en BF16 (WikiText-2 con 80 fragmentos de 512 tokens; texto reservado con 40 fragmentos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Texto reservado KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 16,00 GB | 0,028544 | 93,56 % | 0,036375 | 94,11 % |
| Xylolabs MLX 8-bit | 29,080144 GB | 0,002949 | 97,995 % | 0,001016 | 98,559 % |
| Xylolabs MLX 6-bit | 22,356806 GB | 0,005205 | 97,564 % | 0,003258 | 98,029 % |
| Xylolabs MLX 3-bit | 13,901351 GB | 0,081288 | 88,784 % | 0,114786 | 88,716 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 16,0 GB solo para los pesos en 4 bits, mas el drafter MTP de 500 MB y la memoria para el contexto y el estado de ejecucion. Se recomienda un minimo de 24 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3 y M4, especialmente variantes Pro, Max y Ultra con 24 GB o mas de memoria unificada). No esta pensado para GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Mac con 24 GB o mas de memoria unificada. No es compatible con GPU de consumo NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: `mlx-lm` (version 0.32.2) y `oMLX` (version >= 0.8.6rc1). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que requieren otros formatos de pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La decodificacion especulativa con el drafter MTP puede reducir la latencia en `oMLX`, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-4bit | 27B (sin verificar) | no disponible | MLX safetensors | Apache 2.0 | 16,00 GB |
| Xylolabs/Qwen3.6-27B-MLX-8bit | 27B (sin verificar) | no disponible | MLX safetensors | Apache 2.0 | 29,08 GB |
| Xylolabs/Qwen3.6-27B-MLX-6bit | 27B (sin verificar) | no disponible | MLX safetensors | Apache 2.0 | 22,36 GB |
| Xylolabs/Qwen3.6-27B-MLX-3bit | 27B (sin verificar) | no disponible | MLX safetensors | Apache 2.0 | 13,90 GB |
| Qwen/Qwen3.6-27B (BF16) | 27B (sin verificar) | no disponible | safetensors | Apache 2.0 | no disponible |

Las variantes de 6 y 8 bits ofrecen mayor fidelidad (top-1 de 97,56 % y 97,995 % en WikiText-2) a cambio de mayor tamano. La variante de 3 bits reduce el tamano a 13,90 GB pero baja el top-1 a 88,78 %. La version 4-bit representa el punto intermedio con 16,00 GB y 93,56 % de top-1.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredarse del modelo base Qwen3.6-27B, pueden existir sesgos propios del entrenamiento original.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el modo thinking activado por defecto puede mitigarlo en tareas de razonamiento, pero no lo elimina.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en esta publicacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el aviso NOTICE del repositorio debe respetarse al redistribuir.
- Caveat importante: esta publicacion contiene unicamente pesos de texto en MLX; aunque el pipeline declara `image-text-to-text`, no incluye capacidades de vision funcionales en este repositorio.
- Compatibilidad restringida: solo funciona con `mlx-lm` y `oMLX` en Apple Silicon; no es utilizable en entornos con GPU NVIDIA, AMD ni en servidores Linux con CUDA.
- El recuento de parametros de 27B proviene del nombre del modelo base y no ha sido verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- La cuantizacion de 4 bits introduce divergencia respecto a BF16 (KL de 0,0285 en WikiText-2), lo que puede afectar a tareas sensibles a la precision numerica.
- El drafter MTP requiere `oMLX >= 0.8.6rc1`; en versiones anteriores no estara disponible la decodificacion especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-27b-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
