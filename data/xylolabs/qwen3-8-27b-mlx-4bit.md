# Xylolabs/Qwen3.8-27B-MLX-4bit

## Resumen

Qwen3.8-27B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs en formato MLX (safetensors) para su uso con `mlx-lm` y `oMLX` en hardware Apple Silicon. El modelo base es un modelo multimodal de Qwen con 27.000 millones de parametros, orientado a tareas de image-text-to-text y conversacion. Esta version concreta contiene unicamente los pesos de texto en 4 bits, con un tamano de repositorio de 15,7 GB, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en equipos con memoria unificada limitada (Mac con 24-32 GB de RAM) manteniendo una fidelidad alta respecto a los pesos BF16 originales: la model card reporta una concordancia top-1 del 92,2% en WikiText-2 y del 93,9% en chat. Ademas, incluye un drafter MTP de 8 bits (500 MB) para decodificacion especulativa en `oMLX`, lo que reduce la latencia de generacion.

Conviene senalar que la model card describe estos pesos como "text-only", por lo que, aunque el pipeline tag es image-text-to-text y el modelo base es multimodal, esta cuantizacion no incluye el codificador de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; familia qwen3_5 segun tags) |
| Parametros totales | 27B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien 3-bit, 6-bit, 8-bit y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` (drafter MTP de 8 bits, 500 MB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los tags indican la familia `qwen3_5` y el pipeline `image-text-to-text`, lo que sugiere un transformer multimodal del que esta cuantizacion solo conserva la parte de texto. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion de Xylolabs (repositorio `tensix-bfp-gptq`), que reporta metricas de divergencia KL y concordancia top-1 frente a los pesos BF16 en tres conjuntos: WikiText-2, chat y held-out. Ademas, se incluye un drafter MTP (multi-token prediction) de 8 bits con 29 tensores `language_model.mtp.*` para decodificacion especulativa en `oMLX >= 0.8.6rc1`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Modo de razonamiento activado por defecto ("thinking mode"); puede desactivarse con `--chat-template-config '{"enable_thinking": false}'`.
- Decodificacion especulativa mediante drafter MTP en `oMLX`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision: el modelo base es image-text-to-text, pero esta cuantizacion es text-only segun la model card.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo de 27B en equipos Apple Silicon con 24-32 GB de memoria unificada usando `mlx-lm` o `oMLX`, gracias a los 15,6 GB de pesos en 4 bits.
- Asistentes conversacionales locales: el modelo mantiene un 93,9% de concordancia top-1 con BF16 en chat, adecuado para chatbots de uso personal o interno sin conexion.
- Desarrollo y prototipado en portatil: probar prompts y plantillas de chat antes de desplegar en servidor, con la misma familia de modelos.
- Generacion de texto con razonamiento: el modo thinking por defecto permite tareas que requieren cadenas de razonamiento, desactivable cuando se prioriza latencia.
- Decodificacion especulativa en produccion local: con el drafter MTP en `oMLX`, reducir la latencia en aplicaciones interactivas.
- Evaluacion comparativa de cuantizaciones: usar las metricas KL/top-1 publicadas para decidir entre 4-bit, 6-bit u 8-bit segun la memoria disponible y la fidelidad requerida.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a los pesos BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 15,633 GB | 0,024419 | 92,245% | 0,033275 | 93,908% | 0,044713 | 92,137% |
| Xylolabs MLX 8-bit | 29,080 GB | 0,000384 | 99,186% | 0,001776 | 99,294% | 0,000244 | 99,078% |
| Xylolabs MLX 6-bit | 22,357 GB | 0,001938 | 97,304% | 0,005080 | 97,804% | 0,003460 | 97,755% |
| Xylolabs Q4_K_M (GGUF ref) | 16,564 GB | 0,007451 | 96,123% | 0,014151 | 96,510% | 0,018714 | 95,804% |
| Xylolabs MLX 3-bit | 13,901 GB | 0,071032 | 88,755% | 0,134871 | 88,892% | 0,124342 | 88,147% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 15,6 GB para los pesos en 4 bits, mas overhead de KV cache y runtime; se recomienda un Mac con al menos 24 GB de memoria unificada, y 32 GB para contextos largos.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en configuraciones Pro/Max/Ultra); no aplica a GPU NVIDIA porque el formato MLX es especifico de Apple.
- Cabe en consumer GPU: si, en Mac con memoria unificada suficiente; no en GPU NVIDIA con menos de 16 GB de VRAM sin convertir a otro formato.
- Opciones de despliegue: `mlx-lm==0.32.2` (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para decodificacion especulativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Fidelidad top-1 (WikiText-2) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Xylolabs MLX 4-bit | 15,63 GB | no disponible | 92,245% | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs MLX 6-bit | 22,36 GB | no disponible | 97,304% | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs MLX 8-bit | 29,08 GB | no disponible | 99,186% | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs Q4_K_M (GGUF) | 16,56 GB | no disponible | 96,123% | Apache 2.0 | Hugging Face (GGUF) |
| Xylolabs MLX 3-bit | 13,90 GB | no disponible | 88,755% | Apache 2.0 | Hugging Face (MLX) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit degrada la fidelidad respecto a 6-bit y 8-bit (top-1 de 92,2% frente a 97,3% y 99,2% en WikiText-2); para tareas sensibles a precision puede ser insuficiente.
- La model card indica que son pesos text-only: no incluye el codificador de vision aunque el modelo base sea multimodal.
- Formato MLX exclusivo para Apple Silicon; no es portable a vLLM, TGI ni llama.cpp sin conversion.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; revisar `NOTICE` por los avisos de conversion y cuantizacion.
- El recuento de parametros no esta verificado por el autor y no debe usarse para inferir VRAM.
- Idiomas soportados no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3.8-27b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (en el repositorio del modelo)
